"""Download the free "Mathematics for Machine Learning" PDF from the book's official site.

The PDF is not committed to this repo (see .gitignore); run this script instead.
Run: uv run scripts/download_book.py
"""

import urllib.request
from pathlib import Path

BOOK_URL = "https://mml-book.github.io/book/mml-book.pdf"
DEST = Path("data/raw/mml-book.pdf")


def main() -> None:
    if DEST.exists():
        print(f"already downloaded: {DEST}")
        return
    DEST.parent.mkdir(parents=True, exist_ok=True)
    print(f"downloading {BOOK_URL}")
    urllib.request.urlretrieve(BOOK_URL, DEST)
    print(f"saved {DEST} ({DEST.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
