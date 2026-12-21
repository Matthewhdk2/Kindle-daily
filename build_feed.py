#!/usr/bin/env python3
"""Update feed.xml for Matthew's daily Kindle newspaper, "The Claude Times".

Each day's edition is one RSS <item> with the full newspaper HTML embedded in
<content:encoded>. KOReader's News Downloader reads this feed over Wi-Fi and
renders each edition as a book. Keeps the most recent N editions.

Usage:
  build_feed.py --title "The Claude Times" --html body.html [--feed feed.xml] [--keep 14]
The --html file holds the <body> inner HTML of the edition.
"""
import argparse, datetime, html, os, re
from email.utils import format_datetime

SITE_TITLE = "The Claude Times"
SITE_LINK  = "https://raw.githubusercontent.com/Matthewhdk2/kindle-daily/main/feed.xml"
SITE_DESC  = "A daily newspaper generated each morning for Matthew."

ITEM_RE = re.compile(r"<item>.*?</item>", re.S)

def new_item(title, body_html, when):
    guid = when.strftime("%Y-%m-%d")
    pub  = format_datetime(when)
    return (
        "    <item>\n"
        f"      <title>{html.escape(title)} \u2014 {when.strftime('%A %d %B %Y')}</title>\n"
        f"      <link>{html.escape(SITE_LINK)}#{guid}</link>\n"
        f"      <guid isPermaLink=\"false\">{guid}</guid>\n"
        f"      <pubDate>{pub}</pubDate>\n"
        f"      <description>{html.escape(title)} for {when.strftime('%d %B %Y')}</description>\n"
        f"      <content:encoded><![CDATA[{body_html}]]></content:encoded>\n"
        "    </item>"
    )

def wrap(items_xml):
    now = format_datetime(datetime.datetime.now(datetime.timezone.utc))
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/">\n'
        '  <channel>\n'
        f'    <title>{html.escape(SITE_TITLE)}</title>\n'
        f'    <link>{html.escape(SITE_LINK)}</link>\n'
        f'    <description>{html.escape(SITE_DESC)}</description>\n'
        f'    <lastBuildDate>{now}</lastBuildDate>\n'
        f'{items_xml}\n'
        '  </channel>\n'
        '</rss>\n'
    )

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--title", default=SITE_TITLE)
    ap.add_argument("--html", required=True)
    ap.add_argument("--feed", default="feed.xml")
    ap.add_argument("--keep", type=int, default=14)
    a = ap.parse_args()
    body = open(a.html, encoding="utf-8").read()
    when = datetime.datetime.now(datetime.timezone.utc)
    item = new_item(a.title, body, when)
    old = [i for i in (ITEM_RE.findall(open(a.feed, encoding="utf-8").read()) if os.path.exists(a.feed) else [])
           if f"<guid isPermaLink=\"false\">{when.strftime('%Y-%m-%d')}</guid>" not in i]
    items = ([item] + old)[:a.keep]
    open(a.feed, "w", encoding="utf-8").write(wrap("\n".join(items)))
    print(f"Wrote {a.feed} with {len(items)} edition(s).")

if __name__ == "__main__":
    main()
