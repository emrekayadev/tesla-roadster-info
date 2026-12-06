#!/usr/bin/env python3
"""Site check: 13 languages x 3 widths. Flags leftover Turkish text, horizontal scroll and JS errors.
Usage: python3 _tools/scan.py   (needs playwright + chromium). Exit code 1 on any problem."""
import re, socket, subprocess, sys, time, os
from playwright.sync_api import sync_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root (this file lives in _tools/)
LANGS = ['tr', 'en', 'ar', 'de', 'es', 'fr', 'hi', 'it', 'ja', 'ko', 'pt', 'ru', 'zh']
WIDTHS = [390, 820, 1440]
EXPECTED_LEFTOVERS = 3  # intentional: two unofficial Turkish title translations + the 'Türkçe çevirisi (gayriresmî)' label

sock = socket.socket(); sock.bind(('127.0.0.1', 0)); port = sock.getsockname()[1]; sock.close()
srv = subprocess.Popen(['python3', '-m', 'http.server', str(port), '--directory', REPO, '--bind', '127.0.0.1'],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.0)
URL = f'http://127.0.0.1:{port}/index.html'

WALK = """() => {
  const skip = el => el.closest('script,style,noscript,.menu-btn,[data-count],[data-lang],[data-unit]');
  const out = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) {
    const p = n.parentElement; if (!p || skip(p)) continue;
    const t = n.nodeValue.replace(/\\s+/g, ' ').trim(); if (t) out.push(t);
  }
  return out;
}"""

def run():
    errors = []
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        tr_nodes = None
        for lang in LANGS:
            ctx = b.new_context(locale='tr-TR', timezone_id='Europe/Istanbul', viewport={'width': 1440, 'height': 900})
            page = ctx.new_page()
            page.on('pageerror', lambda e, l=lang: errors.append((l, 'pageerror', str(e))))
            page.on('console', lambda m, l=lang: errors.append((l, 'console', m.text)) if (m.type == 'error' and 'ERR_TUNNEL' not in m.text) else None)
            page.goto(URL, wait_until='load')
            if lang != 'tr':
                page.evaluate("c => { const b = document.querySelector('[data-lang=\"' + c + '\"]'); b.click(); }", lang)
                page.wait_for_timeout(700)
            nodes = page.evaluate(WALK)
            if lang == 'tr':
                tr_nodes = set(nodes)
            else:
                left = sorted({t for t in nodes if t in tr_nodes and re.search(r'[çğıöşüÇĞİÖŞÜ]|\b(ve|için|bir|ile|göre)\b', t)})
                print(f'[{lang}] leftover TR strings: {len(left)}')
                if len(left) != EXPECTED_LEFTOVERS:
                    errors.append((lang, 'leftover', f'{len(left)} Turkish strings left (expected {EXPECTED_LEFTOVERS})'))
                for t in left[:40]:
                    print('    ', t[:110])
            for wd in WIDTHS:
                page.set_viewport_size({'width': wd, 'height': 900})
                page.wait_for_timeout(150)
                ov = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                if ov > 1:
                    errors.append((lang, 'hscroll', f'{wd}px overflow {ov}'))
            ctx.close()
        b.close()
    print('ERRORS:', errors if errors else 'none')
    return not errors

ok = False
try:
    ok = run()
finally:
    srv.terminate()
sys.exit(0 if ok else 1)
