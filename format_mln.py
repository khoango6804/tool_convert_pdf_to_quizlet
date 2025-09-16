from pathlib import Path
import re
import sys


ANSWER_RAW = re.compile(r"^[A-Da-d]{1,4}\s*$")
ANSWER_TABBED = re.compile(r"^\t[A-Da-d]{1,4}\s*$")


def is_noise(line: str) -> bool:
    s = line.strip()
    if not s:
        return False
    if re.fullmatch(r"\d+\s*/\s*\d+", s):
        return True
    low = s.lower()
    if "quizlet.com" in low:
        return True
    if s.startswith("MLN") or "NHUNG HOÀNG" in s or "NHUNG HOÀNG" in s:
        return True
    if "Học trực tuyến" in s or "Hoc trực tuyến" in s:
        return True
    return False


def format_lines(lines: list[str]) -> list[str]:
    out: list[str] = []
    for ln in lines:
        if is_noise(ln):
            continue

        # indent pure answer keys
        if ANSWER_RAW.fullmatch(ln.strip()):
            if not ln.startswith("\t"):
                ln = "\t" + ln.strip()
            out.append(ln)
            # insert separator after each answer
            out.append("=")
            continue

        # keep other lines (and avoid duplicating separators)
        if ln.strip() == "=":
            # ensure single '=' (will be reinserted on answers)
            continue
        out.append(ln)

    return out


def process(path: Path) -> None:
    text = path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    formatted = format_lines(lines)
    path.write_text("\n".join(formatted), encoding="utf-8-sig")


if __name__ == "__main__":
    target = Path(sys.argv[1] if len(sys.argv) > 1 else "mln.txt")
    process(target)
    print(f"Formatted: {target}")


