#!/usr/bin/env python3
"""Save the overview of a finished recap as a picture, 1080 x 1920.

    python3 shots.py out/index.html out/my-aura.png

Needs a browser and the Python package playwright. Without them it says so and makes nothing.
It shows the card, so nobody gets it before they have opened the pack themselves.
"""
import glob, os, shutil, sys

if len(sys.argv) != 3:
    sys.exit(__doc__)
src, out = map(os.path.abspath, sys.argv[1:])
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit('no picture: playwright is not here')

names = ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser')
paths = [os.environ.get('CHROME'), None] + [shutil.which(n) for n in names] \
    + sorted(glob.glob('/opt/pw-browsers/chromium*/chrome-linux*/chrome'))
with sync_playwright() as p:
    b = None
    for i, path in enumerate(paths):
        if path or i == 1:
            try:
                b = p.chromium.launch(executable_path=path, args=['--no-sandbox'])
                break
            except Exception:
                pass
    if not b:
        sys.exit('no picture: no browser that starts')
    g = b.new_page(viewport={'width': 411, 'height': 750}, accept_downloads=True)
    g.goto('file://' + src)
    g.wait_for_timeout(1500)
    # walk to the last page and press its own Save button
    for _ in range(60):
        if g.evaluate("document.getElementById('stage').dataset.page") == 'summary':
            break
        g.keyboard.press('ArrowRight')
        g.wait_for_timeout(400)
    else:
        sys.exit('no picture: the page did not get to its end')
    g.wait_for_timeout(1500)
    with g.expect_download(timeout=60000) as d:
        g.click('#keep')
    d.value.save_as(out)
    b.close()
print('%s: ready, %d KB' % (out, os.path.getsize(out) // 1024))
