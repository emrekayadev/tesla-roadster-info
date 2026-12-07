# Daily update guide (for the scheduled task)

This folder is not published by GitHub Pages (underscore folders are skipped by Jekyll). It holds what an unattended run needs. Everything the task produces lives **in this repository only**: no other repos, no artifacts, no docs, no issues, no mails written by you.

## Goal
Every day: (1) check current reliable sources, (2) keep the site up to date whenever a change is confirmed, (3) write the report form `_tools/RAPOR.md` and commit it, even when the site did not change.

## Hard rules
- Never redesign or restyle the site (luxury look: black `#050506`, red `#E31937`). Surgical text edits only. No new sections.
- Keep the academic flying-car articles (part of a homework assignment). Keep photo credits and the footer as they are.
- Do not touch LinkedIn, accounts or settings. Never write secrets into files.
- Writing style: short, clear Turkish. Numbers: Turkish uses a thousands dot (2.450). Dates like "3 Aralık 2026".
- Do not delete existing sourced information just because it is old. Prefer additive wording ("3 Aralık 2026'da Musk ... dedi") over rewriting.
- If sources conflict or only weak sources exist: do not change the site, say so in the report.

## Source tiers (what counts as reliable)
- **A, official/primary:** tesla.com (roadster page, press), Tesla investor relations (shareholder-meeting webcast, deck, transcripts, 8-K, quarterly updates), Tesla's and Musk's official X posts (as statements by them), the FAA and other regulators for their own statements, the SciOpen record for the academic piece.
- **B, reliable press:** Reuters, AP, Bloomberg, CNBC, The Verge, Electrek, Fortune, CBS News, InsideEVs, The Drive, Motor1, Car and Driver, Autocar, TechCrunch, Engadget.
- **C, specialist/enthusiast blogs (may corroborate, never sole source):** Teslarati, Not a Tesla App, Teslanorth, Drive Tesla (Canada), Supercar Blondie. Aggregator/SEO sites, social-media rumours and AI-generated pages are never sources.

## When to change the site
1. **What Tesla itself states** (specs, prices, deposit/reservation terms, dates Tesla gives): one tier-A source is enough. Word it as Tesla's statement ("Tesla'ya göre ...").
2. **What Musk says** (shareholder meeting, X): add as "Musk ... dedi", never as a guarantee, when the transcript/webcast (A) shows it, or at least two outlets report it (one of them tier B).
3. **Third-party facts** (delivery counts, legal/regulatory, analysis): at least two independent tier-B sources.
4. Tesla's performance numbers (0-60 mph 0.8 s etc.) stay labelled as Tesla's claims until independent testing exists.
5. Timeline rows (`#soz-gercek`): add a row only for a new dated statement whose target year differs from the previous row, or that follows a delay. A repeated target goes into the FAQ text instead of a new row.
6. When a change is confirmed, update every place the fact appears (hero, cards, comparison, FAQ, quiz, timeline, sources list with real title and date), then the "Son güncelleme" stamp.

## Facts already verified on 2026-12-03 (re-check them first)
- Second-gen Roadster unveiled 15 Oct 2026 at SpaceX McGregor, Texas (delayed from 1 Oct, weather). Trims: Performance, Thrust, Rocket (Rocket invitation-only). Deposits: $50,000 for Performance ($5,000 now, rest within 10 days), $250,000 for Thrust. Final price not announced. Reservation terms: no guarantee of delivery date; refundable until purchase agreement is signed.
- First-gen: ~2,450 **delivered** (not "produced"), sold in 30+ countries, 2008-2012, Lotus Elise-based chassis.
- Lv et al. 2025 (Communications in Transportation Research, 5(4), 100213) is an **Editorial**. SciOpen on 2026-12-03: Web of Science 19, Scopus 18. Update the counts line only if SciOpen shows different numbers.
- Deliberately not added: a fourth "base" trim (only some sources mention it). Revisit only if Tesla confirms it.

## Candidate news already seen (evaluate in the first run, decide by the rules above)
- 3 Dec 2026 Tesla annual shareholder meeting (Giga Texas): Musk said he is confident of Roadster deliveries in 2028, and answering a Founders Series holder that "there will be a variant" at $250,000, with its content still to be decided; he did not confirm whether the $250,000 deposit covers Thrust. Seen at Drive Tesla (Canada), Supercar Blondie, Teslanorth (also a transcript). Look for the webcast/transcript or tier-B coverage. The site currently says "Nihai fiyat açıklanmadı", which remains correct. The timeline already ends at a 2028 target, so this is likely FAQ wording ("Yeni Roadster ne zaman üretilecek?" and the price FAQ), not a new row.

## Site structure (index.html + lang/*.js)
- Single-file vanilla HTML/CSS/JS. Turkish text in the HTML is the source of truth; translation keys are the whitespace-normalised Turkish text nodes.
- English lives inline: `const EN = {` ... `};` (JSON-compatible object, 2-space indent, parseable with `json.loads`), located before `const ATTR_EN = {`.
- The other 11 languages (ar de es fr hi it ja ko pt ru zh) are `lang/<code>.js`: `window.RL[code]={locale,htmlLang,dir,title,description,ui,text,attr}`. They round-trip with `json.dumps(d, ensure_ascii=False, indent=1)`. They are lazy-loaded with a cache-buster in the loader string `'.js?v=N'` (tail of index.html, after the EN dict). **Bump N whenever any lang file changes.**
- Every changed or new Turkish string needs a new key in the EN dict and in all 11 lang files; delete the stale old key everywhere. Latin-only text (English article titles, APA citations, source titles, URLs) is not a dictionary key: edit it in the HTML only.
- The walker that collects text skips `.menu-btn, [data-count], [data-lang], [data-unit]`.
- Translation checks: digits of a translation must match the Turkish source as a multiset (ja/ko/zh exempt). Arabic: wrap `>`, `<` and mixed numbers in U+2066 ... U+2069. French thousands separator U+202F, Russian U+00A0. Decimal comma in de/es/fr/it/pt/ru, decimal point in ja/ko/zh/hi/ar/en.
- "Son güncelleme" stamp (sources section): `<time datetime="YYYY-MM-DD">D Month YYYY</time>`. Change it only in a run that changes site content, and update its translation key in every language.
- Timeline rows: `<li><span class="slip-when">Month YYYY</span><span class="slip-track" aria-hidden="true"><i class="slip-bar" style="--a:N; --t:N; --dd:Xs"></i></span><span class="slip-goal"><small>Hedef</small><b>YYYY</b></span></li>`. `--a` and `--t` are year offsets from 2017 (axis 2017-2028, 11 units). Keep `--dd` increasing by 0.15 s per row.

## Procedure
1. Add and clone the repo (`emrekayadev/tesla-roadster-info`, push access), work on `main`, read this guide and `_tools/RAPOR.md`.
2. Check window: from the date in "Son kontrol" of `_tools/RAPOR.md` (initially 3 Dec 2026) until today.
3. Research: at least 4 different WebSearch queries (Tesla shareholder/earnings statements, Musk statements, price, production/delivery date, reservation terms, plus outlet names), then WebFetch the result URLs (tesla.com and some sites refuse direct fetches; then rely on search snippets of other sources and say so).
4. Compare with the facts above and the visible text of `index.html`. Decide per "When to change the site".
5. Site change confirmed: edit the HTML, the EN dict and all 11 lang files together (write a small Python script, validate digits), add or update source links with real titles and dates, update the stamp.
6. Run `python3 _tools/scan.py` (needs playwright with chromium; `pip install --break-system-packages` if missing) whenever site files changed. It must print `ERRORS: none` and exactly 3 leftover Turkish strings per language. If it fails and you cannot fix it, revert the site files and report the problem; still write the report.
7. Write `_tools/RAPOR.md` (template below), overwriting the top part with today's report and appending one line to the history table (keep the last 60 lines).
8. Commit (site files + report together if both changed; otherwise only the report), message in Turkish like "Günlük kaynak kontrolü: 8 Aralık 2026, değişiklik yok" or "... siteyi güncelledi: <ne>", ending with the attribution lines given in your system reminder. `git push origin main`; if rejected, `git pull --rebase origin main` and push again.
9. Final answer (this is what the e-mail notification shows): start with "Sonuç: değişiklik yok" / "Sonuç: site güncellendi: <ne>" / "Sonuç: hata: <ne>", then at most 4 short lines, then the link https://github.com/emrekayadev/tesla-roadster-info/blob/main/_tools/RAPOR.md

## RAPOR.md template (the "form")
```
# Günlük kaynak doğrulama formu
**Tarih:** D Month YYYY, HH:MM (İstanbul)
**Son kontrol:** D Month YYYY
**Sonuç:** Değişiklik yok | Site güncellendi | Hata
**Kontrol aralığı:** <başlangıç> – <bugün>

## Siteye uygulanan değişiklikler
(Yoksa "Yok".) Tablo: # | Bölüm | Eski | Yeni | Dayanak (kaynak, tarih)

## İncelenen kaynaklar
Tablo: Kaynak | Bağlantı | Tarih | Katman (A/B/C) | Ne diyor | Kullanıldı mı?

## Siteyle karşılaştırılan iddialar
Fiyat/rezervasyon, paketler, teslimat hedefi, FAA, birinci nesil rakamlar, Lv makalesi sayıları ... her biri: doğru / değişti / belirsiz.

## Görülüp eklenmeyenler ve nedeni

## Tarama
ERRORS: none, her dilde 3 artık satır (yalnızca site dosyaları değiştiyse; aksi hâlde "Gerekmedi").

## Sorunlar / notlar

## Geçmiş
| Tarih | Sonuç | Kısa not |
```
