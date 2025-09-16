from pathlib import Path
import re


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


def should_indent_answer(line: str) -> bool:
    s = line.strip()
    if not s:
        return False
    if re.fullmatch(r"[A-Da-d]{1,4}", s):
        return True
    return False


def clean_file(path: Path) -> None:
    text = path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    out_lines = []
    for ln in lines:
        if is_noise(ln):
            continue
        if should_indent_answer(ln):
            if not ln.startswith("\t"):
                out_lines.append("\t" + ln.strip())
            else:
                out_lines.append(ln)
            continue
        out_lines.append(ln)
    path.write_text("\n".join(out_lines), encoding="utf-8-sig")


if __name__ == "__main__":
    clean_file(Path("mln.txt"))
    print("Cleaned mln.txt")


