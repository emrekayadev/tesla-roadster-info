# Daily update guide (for the scheduled task)

This folder is not published by GitHub Pages (underscore folders are skipped by Jekyll). It holds what an unattended run needs.

## Goal
Once a day, compare the site's facts with current reliable sources. Change the site **only** when a fact is confirmed to have changed or to be wrong. If nothing is confirmed, do not commit and do not push.

## Hard rules
- Never redesign or restyle the site (luxury look: black `#050506`, red `#E31937`). Surgical text edits only. No new sections.
- Keep the academic flying-car articles (part of a homework assignment). Keep photo credits and the footer as they are.
- Do not add rumours, tweets or single-source claims. A change needs **two independent reliable sources** (Electrek, Fortune, Reuters, CBS News, The Verge, InsideEVs, The Drive, Teslarati ...) or Tesla's own page for Tesla's own statements (price, reservation terms, delivery dates).
- Tesla's performance numbers (0-60 mph 0.8 s etc.) stay labelled as Tesla's claims until independent testing exists.
- Do not touch LinkedIn, accounts or settings. Never write secrets into files.
- Writing style: short, clear Turkish. Numbers: Turkish uses a thousands dot (2.450). Dates like "3 Aralık 2026".

## Facts already verified on 2026-12-03 (re-check these first, they are the likely movers)
- Second-gen Roadster unveiled 15 Oct 2026 at SpaceX McGregor, Texas (delayed from 1 Oct, weather). Trims: Performance, Thrust, Rocket (Rocket invitation-only). Deposits: $50,000 for Performance ($5,000 now, rest within 10 days), $250,000 for Thrust. Final price not announced. Reservation terms: no guarantee of delivery date; refundable until purchase agreement is signed.
- Production start date of the new Roadster: not confirmed by Tesla. The timeline chart (`#soz-gercek`) lists only dated, sourced statements. Add a row only for a new dated statement from Tesla/Musk reported by two outlets.
- First-gen: ~2,450 **delivered** (not "produced"), sold in 30+ countries, 2008-2012, Lotus Elise-based chassis.
- Lv et al. 2025 (Communications in Transportation Research, 5(4), 100213) is an **Editorial**, not peer-reviewed research. Citation counts shown on its SciOpen page on 2026-12-03: Web of Science 19, Scopus 18. Update the counts line (and its date) only if SciOpen shows different numbers.
- Deliberately not added: a fourth "base" trim (only some sources mention it). Revisit only if Tesla confirms it.

## Site structure (index.html + lang/*.js)
- Single-file vanilla HTML/CSS/JS. Turkish text in the HTML is the source of truth; translation keys are the whitespace-normalised Turkish text nodes.
- English lives inline: `const EN = {` ... `};` (JSON-compatible object, 2-space indent, parseable with `json.loads`), located before `const ATTR_EN = {`.
- The other 11 languages (ar de es fr hi it ja ko pt ru zh) are `lang/<code>.js`: `window.RL[code]={locale,htmlLang,dir,title,description,ui,text,attr}`. They round-trip with `json.dumps(d, ensure_ascii=False, indent=1)`. They are lazy-loaded with a cache-buster in the loader string `'.js?v=N'` (tail of index.html, after the EN dict). **Bump N whenever any lang file changes.**
- Every changed or new Turkish string needs a new key in the EN dict and in all 11 lang files; delete the stale old key everywhere. Latin-only text (English article titles, APA citations, source titles, URLs) is not a dictionary key: edit it in the HTML only.
- The walker that collects text skips `.menu-btn, [data-count], [data-lang], [data-unit]`.
- Translation checks: digits of a translation must match the Turkish source as a multiset (ja/ko/zh exempt). Arabic: wrap `>`, `<` and mixed numbers in U+2066 ... U+2069. French thousands separator U+202F, Russian U+00A0. Decimal comma in de/es/fr/it/pt/ru, decimal point in ja/ko/zh/hi/ar/en.
- "Son güncelleme" stamp (sources section): `<time datetime="YYYY-MM-DD">D Month YYYY</time>`. Change it only in a run that changes content, and update its translation key in every language.
- Timeline rows (`#soz-gercek`): `<li><span class="slip-when">Month YYYY</span><span class="slip-track" aria-hidden="true"><i class="slip-bar" style="--a:N; --t:N; --dd:Xs"></i></span><span class="slip-goal"><small>Hedef</small><b>YYYY</b></span></li>`. `--a` and `--t` are year offsets from 2017 (axis 2017-2028, 11 units). Keep `--dd` increasing by 0.15 s per row.

## Procedure
1. Add and clone the repo (`emrekayadev/tesla-roadster-info`, push access), work on `main`, read this guide.
2. Search for news since the last commit date (`git log -1 --format=%cd`). Use WebSearch first, then WebFetch on URLs that appeared in results (tesla.com and some sites refuse direct fetches).
3. Compare with the facts above and with `index.html` visible text. Decide what is **confirmed** changed or wrong.
4. Nothing confirmed: stop. No commit, no push. Report "değişiklik yok" plus what you checked.
5. Something confirmed: edit the HTML, the EN dict and all 11 lang files together (write a small Python script that edits the part of index.html before `const EN = {`, the EN dict and each lang file, and validates digits). Add or update the source link in the sources section with its real title and date.
6. Run `python3 _tools/scan.py` (needs playwright with chromium; install with pip `--break-system-packages` if missing). It must print `ERRORS: none` and exactly 3 leftover Turkish strings per language. If it fails and you cannot fix it, **do not push**; report the problem.
7. Commit with a clear message, then `git push origin main`. If rejected, `git pull --rebase origin main` and push again. End the commit message with the attribution lines given in your system reminder, if any.
8. Final report in short Turkish: what changed (old -> new, source URLs) or "değişiklik yok", and any problem.
