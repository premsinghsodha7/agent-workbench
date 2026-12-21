"""Explicitly allowlisted, bounded project file access for studio agents."""
from pathlib import Path
import os
import sys
import stat
import subprocess
import select
import signal
import time
import secrets

MAX_BYTES = 64 * 1024
MAX_COMMAND_OUTPUT = 256 * 1024
COMMAND_TIMEOUT = 30

class ProjectFiles:
    def __init__(self, root, paths, edit_paths=(), allow_unittest=False):
        self.root = Path(root).resolve(strict=True)
        if not self.root.is_dir():
            raise ValueError('Project root must be a directory')
        self.paths = {}
        for name in paths:
            path = Path(name)
            if path.is_absolute() or '..' in path.parts or not path.parts:
                raise ValueError(f'Invalid project file path: {name}')
            candidate = self.root / path
            if any((self.root.joinpath(*path.parts[:i])).is_symlink() for i in range(1, len(path.parts) + 1)):
                raise ValueError(f'Symlinks are not permitted: {name}')
            resolved = candidate.resolve(strict=True)
            if not resolved.is_relative_to(self.root) or not resolved.is_file():
                raise ValueError(f'Not a project file: {name}')
            self.paths[path.as_posix()] = resolved
        if not self.paths:
            raise ValueError('Specify at least one --allow-file')
        self.edit_paths = set(edit_paths)
        if not self.edit_paths.issubset(self.paths):
            raise ValueError('Every --edit-file must also be an --allow-file')
        self.allow_unittest = allow_unittest

    def read(self, path):
        if path not in self.paths:
            return 'Access denied: file is not explicitly allowlisted.'
        # Open each component without following symlinks, including after setup.
        parts = Path(path).parts
        fd = None
        try:
            fd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
            for part in parts[:-1]:
                next_fd = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                os.close(fd)
                fd = next_fd
            file_fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
            try:
                if not stat.S_ISREG(os.fstat(file_fd).st_mode):
                    return 'Access denied: not a regular file.'
                with os.fdopen(file_fd, 'rb', closefd=False) as f:
                    data = f.read(MAX_BYTES + 1)
            finally:
                os.close(file_fd)
            if len(data) > MAX_BYTES:
                return 'Access denied: file exceeds 64 KiB.'
            return data.decode('utf-8')
        except (OSError, UnicodeError):
            return 'Unable to read file as UTF-8 or path is unsafe.'
        finally:
            if fd is not None:
                os.close(fd)

    def replace(self, path, old, new):
        if path not in self.edit_paths:
            return 'Access denied: file is not explicitly editable.'
        if not old:
            return 'Edit rejected: old text must be nonempty.'
        if old == new:
            return 'Edit rejected: no-op replacement where old and new text are identical.'
        content = self.read(path)
        if content.count(old) != 1:
            return 'Edit rejected: old text must match exactly once in the current file.'
        updated = content.replace(old, new, 1).encode('utf-8')
        if len(updated) > MAX_BYTES:
            return 'Edit rejected: file would exceed 64 KiB.'
        parts = Path(path).parts
        directory = None
        temp = None
        try:
            directory = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
            for part in parts[:-1]:
                next_fd = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=directory)
                os.close(directory)
                directory = next_fd
            original = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=directory)
            try:
                info = os.fstat(original)
                if not stat.S_ISREG(info.st_mode):
                    return 'Edit rejected: not a regular file.'
                with os.fdopen(original, 'rb', closefd=False) as file:
                    current = file.read(MAX_BYTES + 1)
                if current != content.encode('utf-8'):
                    return 'Edit rejected: file changed since it was read.'
            finally:
                os.close(original)
            temp = '.studio-' + secrets.token_hex(12)
            output = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, stat.S_IMODE(info.st_mode), dir_fd=directory)
            with os.fdopen(output, 'wb') as file:
                file.write(updated)
            os.replace(temp, parts[-1], src_dir_fd=directory, dst_dir_fd=directory)
            temp = None
            return 'Edit applied. Inspect and verify the change.'
        except (OSError, UnicodeError):
            return 'Edit failed: unsafe path or file access error.'
        finally:
            if directory is not None:
                if temp is not None:
                    try:
                        os.unlink(temp, dir_fd=directory)
                    except FileNotFoundError:
                        pass
                os.close(directory)

    def run_unittest(self):
        if not self.allow_unittest:
            return 'Access denied: unittest command is not enabled.'
        # This is not a sandbox: test code can perform any action available to the OS user.
        env = {'PATH': os.defpath, 'PYTHONDONTWRITEBYTECODE': '1'}
        proc = None
        finished = False
        try:
            proc = subprocess.Popen([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests'], cwd=self.root,
                                    env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
            deadline = time.monotonic() + COMMAND_TIMEOUT
            output = bytearray()
            while True:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    return 'Command timed out after 30 seconds.'
                readable, _, _ = select.select([proc.stdout], [], [], min(remaining, 0.2))
                if not readable:
                    continue
                chunk = os.read(proc.stdout.fileno(), 8192)
                if not chunk:
                    break
                output.extend(chunk)
                if len(output) > MAX_COMMAND_OUTPUT:
                    return 'Command stopped: output exceeded 256 KiB.'
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                return 'Command timed out after 30 seconds.'
            try:
                return_code = proc.wait(timeout=remaining)
            except subprocess.TimeoutExpired:
                return 'Command timed out after 30 seconds.'
            finished = True
            return f'exit_code={return_code}\n' + bytes(output[-16000:]).decode('utf-8', errors='replace')
        except OSError:
            return 'Command could not be started.'
        finally:
            if proc is not None:
                if not finished:
                    try:
                        os.killpg(proc.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                if proc.poll() is None:
                    proc.wait()
                if proc.stdout is not None:
                    proc.stdout.close()

    def sdk_tools(self, can_write=False):
        from agents import function_tool
        files = self
        @function_tool
        def read_project_file(path: str) -> str:
            """Read a single explicitly allowed UTF-8 project file by its relative path."""
            print("[tool] read_project_file invoked", file=sys.stderr, flush=True)
            return files.read(path)
        tools = [read_project_file]
        if can_write and self.edit_paths:
            @function_tool
            def replace_project_text(path: str, old: str, new: str) -> str:
                """Replace exactly one occurrence of old with new in an explicitly editable file."""
                print("[tool] replace_project_text invoked", file=sys.stderr, flush=True)
                return files.replace(path, old, new)
            tools.append(replace_project_text)
        if can_write and self.allow_unittest:
            @function_tool
            def run_project_unittest() -> str:
                """Run the preapproved Python unittest discovery command in the project."""
                print("[tool] run_project_unittest invoked", file=sys.stderr, flush=True)
                return files.run_unittest()
            tools.append(run_project_unittest)
        return tools
