#!/usr/bin/env python3
"""src/index.template.html に vendor/pdf-lib.min.js を埋め込み、1ファイル完結の index.html を作る。

使い方:  python3 build.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "/*__PDFLIB__*/"


def banner() -> str:
    """ライブラリの直前に置くコメント。THIRD_PARTY_NOTICES.md の全文を入れて、
    index.html を単体で配布してもライセンス表記が欠けないようにする。"""
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    if "*/" in notices:
        raise SystemExit("THIRD_PARTY_NOTICES.md contains '*/' and cannot be put in a comment")
    return "/*! pdf-lib 1.17.1 and bundled libraries -- license notices follow.\n\n" + notices + "\n*/\n"


def main() -> None:
    template = (ROOT / "src" / "index.template.html").read_text(encoding="utf-8")
    lib = (ROOT / "vendor" / "pdf-lib.min.js").read_text(encoding="utf-8")
    head = banner()
    if template.count(PLACEHOLDER) != 1:
        raise SystemExit(f"template must contain {PLACEHOLDER} exactly once")
    for name, text in (("library", lib), ("notices", head)):
        if "</script" in text.lower():
            raise SystemExit(f"{name} contains '</script' and cannot be inlined safely")
    out = template.replace(PLACEHOLDER, head + lib)
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    print(f"wrote index.html ({len(out.encode('utf-8')):,} bytes)")


if __name__ == "__main__":
    main()
