from pathlib import Path
import re


ANSWER_LINE = re.compile(r"^\t[A-Da-d]{1,4}\s*$")


def add_separators(path: Path) -> None:
    text = path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    out: list[str] = []
    for ln in lines:
        # Drop any pre-existing separator lines to avoid duplicates
        if ln.strip() == "=":
            continue
        out.append(ln)
        if ANSWER_LINE.match(ln):
            out.append("=")
    path.write_text("\n".join(out), encoding="utf-8-sig")


if __name__ == "__main__":
    add_separators(Path("mln.txt"))
    print("Inserted '=' after every 1 questions")


