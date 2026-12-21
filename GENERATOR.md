# The Claude Times — daily generator spec

Audience: Matthew (lives in Seeheim-Jugenheim, Germany; English; IB student).
Output: ~10–12 pages, newspaper-style, titled **The Claude Times**.

## Each morning the scheduled task does:
1. `git -C . pull` (get latest feed.xml).
2. Research the day's news with web search (run separate searches per section; verify current, cite nothing older than ~24–48h for breaking items).
3. Write `body.html`: inline <style> + masthead + dated dateline + the sections below, each as news-style articles (headline, byline, 2–4 short paragraphs).
4. `python3 -I build_feed.py --html body.html` (prepends today's edition, keeps last 14).
5. `git add feed.xml && git commit -m "Edition $(date +%F)" && git push`.

## Sections (in order)
1. **Artificial Intelligence** — major/major-ish AI breakthroughs or new models (Anthropic/Claude, Google/Gemini, OpenAI, etc.).
2. **World** — breaking world-politics headlines.
3. **Economics** — markets / economy.
4. **Germany** — the biggest German headlines of the day (reported in English).
5. **United Kingdom** — the biggest English/UK headlines.
6. **IB (IBO)** — ONLY occasionally, and only if a genuinely big IBO story could affect exams. Omit the section entirely on days with nothing major.
7. **The Weather** — forecast for Seeheim-Jugenheim: high/low temp, conditions, rain, wind, sunrise/sunset.

## Notes
- It reflows on the Kindle (e-ink), so it reads like a clean paper — masthead, section heads, headlines, bylines — not literal print columns.
- Keep each article tight; aim for a full but skimmable ~10–12 "pages" of reading.
