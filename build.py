#!/usr/bin/env python3
"""src/index.template.html に vendor/pdf-lib.min.js を埋め込み、1ファイル完結の index.html を作る。

使い方:  python3 build.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "/*__PDFLIB__*/"
BANNER = (
    "/*! pdf-lib 1.17.1 | MIT License | (c) 2019 Andrew Dillon | https://github.com/Hopding/pdf-lib\n"
    " *  bundled: @pdf-lib/standard-fonts (MIT), @pdf-lib/upng (MIT), pako (MIT AND Zlib), tslib (0BSD)\n"
    " *  full license texts: https://github.com/hellboy84/pdf-js-remover/blob/main/THIRD_PARTY_NOTICES.md */\n"
)


def main() -> None:
    template = (ROOT / "src" / "index.template.html").read_text(encoding="utf-8")
    lib = (ROOT / "vendor" / "pdf-lib.min.js").read_text(encoding="utf-8")
    if template.count(PLACEHOLDER) != 1:
        raise SystemExit(f"template must contain {PLACEHOLDER} exactly once")
    if "</script" in lib.lower():
        raise SystemExit("library contains '</script' and cannot be inlined safely")
    out = template.replace(PLACEHOLDER, BANNER + lib)
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    print(f"wrote index.html ({len(out.encode('utf-8')):,} bytes)")


if __name__ == "__main__":
    main()
