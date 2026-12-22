#!/usr/bin/env python3
"""Write books.xml, the OPDS catalogue that KOReader uses to download books.

Lists every .epub in books/. After adding or replacing a book, run
  python3 -I build_books.py
and commit books/ and books.xml. This repo is public: never add a book that
holds personal information.
"""
import datetime, hashlib, html, pathlib, re, zipfile

ROOT = pathlib.Path(__file__).resolve().parent
RAW = "https://raw.githubusercontent.com/Matthewhdk2/kindle-daily/main/"


def metadata(path):
    with zipfile.ZipFile(path) as z:
        container = z.read("META-INF/container.xml").decode("utf-8")
        opf = z.read(re.search(r'full-path="([^"]+)"', container).group(1)).decode("utf-8")
    title = re.search(r"<dc:title[^>]*>(.*?)</dc:title>", opf, re.S)
    author = re.search(r"<dc:creator[^>]*>(.*?)</dc:creator>", opf, re.S)
    # KOReader names the file "author - title", and turns ":" into "_".
    title = html.unescape(title.group(1).strip()) if title else path.stem
    author = html.unescape(author.group(1).strip()) if author else "Claude"
    return title.replace(": ", " - "), author


def entry(path, now):
    title, author = metadata(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()[:32]
    return (
        "  <entry>\n"
        f"    <title>{html.escape(title)}</title>\n"
        f"    <id>urn:sha256:{digest}</id>\n"
        f"    <updated>{now}</updated>\n"
        f"    <author><name>{html.escape(author)}</name></author>\n"
        '    <link rel="http://opds-spec.org/acquisition" type="application/epub+zip"'
        f' href="books/{html.escape(path.name)}"/>\n'
        "  </entry>\n"
    )


def main():
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    books = sorted((ROOT / "books").glob("*.epub"))
    (ROOT / "books.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        "  <id>urn:kindle-daily:books</id>\n"
        "  <title>Kindle books</title>\n"
        f"  <updated>{now}</updated>\n"
        f'  <link rel="self" type="application/atom+xml;profile=opds-catalog;kind=acquisition" href="{RAW}books.xml"/>\n'
        + "".join(entry(b, now) for b in books)
        + "</feed>\n", encoding="utf-8")
    print(f"Wrote books.xml with {len(books)} book(s).")


if __name__ == "__main__":
    main()
