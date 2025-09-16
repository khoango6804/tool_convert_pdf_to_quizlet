from pathlib import Path
import re
import sys


NOISE_PATTERNS = [
    re.compile(r"^\s*\d+\s*/\s*\d+\s*$"),  # page counters
    re.compile(r"quizlet\.com", re.I),
    re.compile(r"Học trực tuyến", re.I),
    re.compile(r"Hoc trực tuyến", re.I),
    re.compile(r"^HCM\d+\b", re.I),
    re.compile(r"^MLN\d+\b", re.I),
    re.compile(r"^\d{1,2}:\d{2} \d{1,2}/\d{1,2}/\d{2,4}", re.I),  # timestamps like 09:53 10/9/25
    re.compile(r"người học", re.I),
    re.compile(r"Thuật ngữ trong học phần này", re.I),
    re.compile(r"đánh giá\)?$", re.I),
]


def clean_file(path: Path) -> None:
    text = path.read_text(encoding="utf-8-sig", errors="ignore")
    out_lines: list[str] = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s:
            out_lines.append(ln)
            continue
        low = s.lower()
        if any(p.search(ln) for p in NOISE_PATTERNS):
            continue
        out_lines.append(ln)
    path.write_text("\n".join(out_lines), encoding="utf-8-sig")


if __name__ == "__main__":
    target = Path(sys.argv[1] if len(sys.argv) > 1 else "hcm.txt")
    clean_file(target)
    print(f"Cleaned: {target}")


