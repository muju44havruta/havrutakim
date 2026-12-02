"""하브루타 독서 300 빌드: src.html + books.txt → 교사용·초등·중학생·고등학생용 HTML 4종."""
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / "src.html").read_text(encoding="utf-8")
books = (here / "books.txt").read_text(encoding="utf-8").strip()
assert "</script" not in books
EDITIONS = [
    ("teacher", "하브루타 독서 300 교사용", "하브루타독서300_교사용.html"),
    ("e", "하브루타 독서 300 초등", "하브루타독서300_초등학생용.html"),
    ("m", "하브루타 독서 300 중학생", "하브루타독서300_중학생용.html"),
    ("h", "하브루타 독서 300 고등학생", "하브루타독서300_고등학생용.html"),
]
for ed, title, name in EDITIONS:
    out = src.replace("/*BOOKS*/", books).replace("/*EDITION*/", ed).replace("/*TITLE*/", title)
    (here / name).write_text(out, encoding="utf-8")
    print("ok", name)
