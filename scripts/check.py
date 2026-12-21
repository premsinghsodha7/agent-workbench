#!/usr/bin/env python3
"""Check required workbench files and relative Markdown links."""
from pathlib import Path
from urllib.parse import unquote
import re
import sys

root = Path(__file__).resolve().parents[1]
required = ["README.md", "AGENTS.md", "docs/architecture.md", "docs/working-agreement.md", "skills/README.md"]
required += [f"skills/{name}/SKILL.md" for name in ("discovery", "planning", "implementation", "verification", "review", "handoff")]
errors = [f"Missing: {name}" for name in required if not (root / name).is_file()]
for path in root.rglob("*.md"):
    if any(part in {".git", ".venv", "vendor"} for part in path.parts):
        continue
    content = path.read_text(encoding="utf-8")
    if path.name == "SKILL.md" and not re.match(r"^---\nname: .+\ndescription: .+\n---\n", content):
        errors.append(f"Invalid skill frontmatter: {path.relative_to(root)}")
    for target in re.findall(r"(?<!!)\[[^]]+\]\(([^)]+)\)", content):
        target = target.split("#", 1)[0].split("?", 1)[0]
        if target and not re.match(r"(?:[a-z]+:|/)", target) and not (path.parent / unquote(target)).exists():
            errors.append(f"Broken link in {path.relative_to(root)}: {target}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Workbench structure and local Markdown links: OK")
