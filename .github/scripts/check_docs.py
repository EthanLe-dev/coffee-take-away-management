"""Check the project's Markdown documents and their relative file links."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
DOCUMENTS = ("README.md", "requirements.md", "PLAN.md", "TASKS.md", "AGENTS.md")


def main():
    errors = []
    for name in DOCUMENTS:
        path = ROOT / name
        if not path.is_file():
            errors.append(f"{name}: missing document")
            continue
        content = path.read_text(encoding="utf-8")
        if not content.strip():
            errors.append(f"{name}: empty document")
        for target in re.findall(r"\]\(([^()\s]+)\)", content):
            link = urlsplit(target)
            if link.scheme or link.netloc or not link.path:
                continue
            if not (path.parent / unquote(link.path)).exists():
                errors.append(f"{name}: missing link target {target}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {len(DOCUMENTS)} project documents.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
