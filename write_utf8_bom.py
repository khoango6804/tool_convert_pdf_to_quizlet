from pathlib import Path


def ensure_utf8_bom(path: str = "mln.txt") -> None:
    p = Path(path)
    data = p.read_text(encoding="utf-8", errors="ignore")
    p.write_text(data, encoding="utf-8-sig")


if __name__ == "__main__":
    ensure_utf8_bom()
    print("Rewrote mln.txt as UTF-8 with BOM")


