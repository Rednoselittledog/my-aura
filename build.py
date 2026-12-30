#!/usr/bin/env python3
"""Make one self-contained recap page.

    python3 build.py data/sample.th.json docs/index.html
    python3 build.py --start th        copy the sample to data/me.json and show it without the class names

Only needs Python 3. The card is the drawn one of the kind with the most jobs.
"""
import base64, glob, json, os, sys

here = os.path.dirname(os.path.abspath(__file__))
at = lambda *p: os.path.join(here, *p)
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
text = lambda f: open(f, encoding='utf-8').read()
KINDS = 'code design story content game ask study system learn write'.split()


def check(d):
    bad = [w['type'] for w in d['work'] if w['type'] not in KINDS]
    if bad:
        sys.exit('unknown kind in "work": %s. Use: %s' % (', '.join(bad), ', '.join(KINDS)))
    gone = [k for k in KINDS if k not in d['types']]
    if gone:
        sys.exit('"types" needs a name for: ' + ', '.join(gone))
    if not any(w['count'] > 0 for w in d['work']):
        sys.exit('"work" has no jobs in it')
    # what the page would drop or trip over without a word
    need = {'shift': ('phases', 2), 'built': ('things', 4), 'habits': ('things', 2), 'taste': ('yes', 2), 'guess': ('options', 2)}
    names = [p.get('page') for p in d['pages']]
    known = 'cover level shift built series taste habits guess streak tease aura summary'.split()
    for n in names:
        if n not in known:
            sys.exit('unknown page "%s". Use: %s' % (n, ', '.join(known)))
    for n in ('cover', 'tease', 'aura', 'summary'):
        if n not in names:
            sys.exit('the page "%s" is missing' % n)
    total = sum(w['count'] for w in d['work'])
    for p in d['pages']:
        n = p['page']
        for x in p.get('phases', []) + p.get('things', []):
            if x.get('type') and x['type'] not in KINDS:
                sys.exit('unknown kind "%s" on the page "%s"' % (x['type'], n))
        if n in need and len(p.get(need[n][0], [])) < need[n][1] or n == 'taste' and len(p.get('no', [])) < 2 \
                or n == 'streak' and p.get('days', 0) < 5 \
                or n == 'series' and sum(x['count'] for x in p.get('sets', [])) < 6:
            print('note: "%s" has too little on it, so it will not be shown (SKILL.md, step 2)' % n)
        c = [o['count'] for o in p.get('options', [])]
        if len(c) > 4 or len(set(c)) < len(c):
            sys.exit('"guess" needs 2 to 4 answers with different counts, the biggest one is right')
        if p.get('months') and sum(p['months']) != total:
            sys.exit('"months" add up to %d, "work" adds up to %d. They must be the same jobs.' % (sum(p['months']), total))


def main(src, out):
    d = json.loads(text(src))
    check(d)
    # most jobs wins; on a tie the later "last" date, then the order above (the page uses the same rule)
    mine = sorted(d['work'], key=lambda w: (w['count'], w.get('last', ''), -KINDS.index(w['type'])))[-1]['type']
    card = json.loads(text(at('cards', mine, 'kit.json')))
    card['img'] = {os.path.basename(f)[:-5]: 'data:image/webp;base64,' + b64(f) for f in sorted(glob.glob(at('cards', mine, '*.webp')))}
    s = text(at('src', 'page.html'))
    for k in ('music', 'card', 'face', 'picture', 'film', 'live'):
        s = s.replace('@@%sjs@@' % k, text(at('src', 'js', k + '.js')).strip())
    s = s.replace('@@by@@', b64(at('src', 'by.webp')))
    for f in glob.glob(at('src', 'fonts', '*.woff2')):
        s = s.replace('@@%s@@' % os.path.basename(f)[:-6], b64(f))
    s = s.replace('@@card@@', json.dumps(card))
    s = s.replace('<html lang="th">', '<html lang="%s">' % d['lang'])
    s = s.replace('@@data@@', json.dumps(d, ensure_ascii=False, indent=1).replace('<', '\\u003c'))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print('%s: ready, %d KB' % (out, len(s.encode()) // 1024))  # the class stays a surprise


def start(lang):
    d = json.loads(text(at('data', 'sample.%s.json' % lang)))
    out = at('data', 'me.json')
    if os.path.exists(out):
        sys.exit(out + ' is there already')
    json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    d['types'] = '(in the file, not shown: the class names are a surprise)'
    d.pop('words')
    print(json.dumps(d, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--start' and sys.argv[2] in ('th', 'en'):
        sys.exit(start(sys.argv[2]))
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
