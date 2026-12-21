"""Explicitly allowlisted, bounded project file access for studio agents."""
from pathlib import Path
import os
import sys
import stat

MAX_BYTES = 64 * 1024

class ProjectFiles:
    def __init__(self, root, paths):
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

    def sdk_tools(self):
        from agents import function_tool
        files = self
        @function_tool
        def read_project_file(path: str) -> str:
            """Read a single explicitly allowed UTF-8 project file by its relative path."""
            print("[tool] read_project_file invoked", file=sys.stderr, flush=True)
            return files.read(path)
        return [read_project_file]
