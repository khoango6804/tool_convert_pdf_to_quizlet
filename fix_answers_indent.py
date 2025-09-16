from pathlib import Path
import re


ANSWER_RE = re.compile(r"^[\t\s]*([A-D]{1,4}|[a-d]{1,4})$")


def should_indent(line: str) -> bool:
    # Only indent if the line is solely composed of letters A-D (1-4 chars)
    # and not like "A." or "A:" (which are options, not the final key)
    stripped = line.strip()
    if not stripped:
        return False
    # Reject if contains punctuation typical of options
    if any(p in stripped for p in (".", ":", ")", "-", ",")):
        return False
    return bool(ANSWER_RE.match(stripped))


def process_file(path: Path) -> None:
    content = path.read_text(encoding="utf-8")
    lines = content.splitlines()
    new_lines = []
    for ln in lines:
        if should_indent(ln):
            if not ln.startswith("\t"):
                new_lines.append("\t" + ln.lstrip())
            else:
                new_lines.append(ln)
        else:
            new_lines.append(ln)
    path.write_text("\n".join(new_lines), encoding="utf-8")


if __name__ == "__main__":
    import sys

    target = Path(sys.argv[1] if len(sys.argv) > 1 else "mln.txt")
    process_file(target)
    print(f"Updated: {target}")


