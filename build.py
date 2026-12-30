#!/usr/bin/env python3
"""Make one self-contained recap page.

    python3 build.py data/sample.th.json docs/index.html
    python3 build.py --start th        copy the sample to data/me.json and show it without the class names
    python3 build.py --web main        write site/web/ for the site, and for chat apps that show a small page (the branch or tag it falls back to)

Only needs Python 3. The card is the drawn one of the kind with the most jobs.
"""
import base64, glob, json, os, sys

here = os.path.dirname(os.path.abspath(__file__))
at = lambda *p: os.path.join(here, *p)
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
text = lambda f: open(f, encoding='utf-8').read()
LIFE = 'job money love home country exam tired'.split()  # the only things of life a page may name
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
    need = {'shift': ('phases', 2), 'built': ('things', 4), 'habits': ('things', 2), 'taste': ('yes', 2), 'guess': ('options', 2), 'words': ('words', 4), 'gacha': ('things', 2)}
    names = [p.get('page') for p in d['pages']]
    known = 'cover level bill race shift weather built series words gacha climb ends life taste habits guess streak tease aura summary'.split()
    for n in names:
        if n not in known:
            sys.exit('unknown page "%s". Use: %s' % (n, ', '.join(known)))
    for n in ('cover', 'tease', 'aura', 'summary'):
        if n not in names:
            sys.exit('the page "%s" is missing' % n)
    if len(names) > 12 and not os.environ.get('AURA_ALL'):
        sys.exit('%d pages are too many. Keep 5 to 7 between the cover and the pack, those that suit this person' % (len(names) - 4))
    total = sum(w['count'] for w in d['work'])
    for p in d['pages']:
        n = p['page']
        for x in p.get('phases', []) + p.get('things', []):
            if x.get('type') and x['type'] not in KINDS:
                sys.exit('unknown kind "%s" on the page "%s"' % (x['type'], n))
        if n in need and len(p.get(need[n][0], [])) < (2 if p.get('few') else need[n][1]) or n == 'taste' and len(p.get('no', [])) < 2 \
                or n == 'streak' and p.get('days', 0) < 5 or n == 'climb' and p.get('count', 0) < 3 \
                or n == 'ends' and not (p.get('first') and p.get('last')) \
                or n in ('bill', 'race') and len(d['work']) < (2 if n == 'bill' else 3) \
                or n == 'series' and sum(x['count'] for x in p.get('sets', [])) < 6:
            print('note: "%s" has too little on it, so it will not be shown (SKILL.md, step 2)' % n)
        if n == 'life' and (not 0 < len(p.get('things', [])) < 4 or any(x.get('topic') not in LIFE for x in p['things'])):
            sys.exit('"life" takes 1 to 3 things, each with a "topic" from: ' + ', '.join(LIFE))
        c = [o['count'] for o in p.get('options', [])]
        if len(c) > 4 or len(set(c)) < len(c):
            sys.exit('"guess" needs 2 to 4 answers with different counts, the biggest one is right')
        if len(p.get('months') or [0] * 12) != 12:
            sys.exit('"months" on "%s" needs twelve counts' % n)
        for k, v in p.get('laps', {}).items():
            if len(v) != 12 or sum(v) != sum(w['count'] for w in d['work'] if w['type'] == k):
                sys.exit('"laps" of "%s" need twelve counts that add up to its count in "work"' % k)
        if p.get('months') and sum(p['months']) != total:
            sys.exit('"months" add up to %d, "work" adds up to %d. They must be the same jobs.' % (sum(p['months']), total))


def look(kind):
    card = json.loads(text(at('cards', kind, 'kit.json')))
    card['img'] = {os.path.basename(f)[:-5]: 'data:image/webp;base64,' + b64(f) for f in sorted(glob.glob(at('cards', kind, '*.webp')))}
    return json.dumps(card)


def page():
    s = text(at('src', 'page.html'))
    for k in ('music', 'card', 'face', 'picture', 'film', 'live'):
        s = s.replace('@@%sjs@@' % k, text(at('src', 'js', k + '.js')).strip())
    s = s.replace('@@by@@', b64(at('src', 'by.webp'))).replace('@@logo@@', text(at('src', 'logo.svg')).strip())
    for f in glob.glob(at('src', 'fonts', '*.woff2')):
        s = s.replace('@@%s@@' % os.path.basename(f)[:-6], b64(f))
    return s


def main(src, out):
    d = json.loads(text(src))
    check(d)
    # a handful of jobs, told by the person: a bigger scale, or the graph is a speck
    if sum(w['count'] for w in d['work']) < 30:
        d.setdefault('yard', max(1, 60 / max(w['count'] for w in d['work'])))
    # most jobs wins; on a tie the later "last" date, then the order above (the page uses the same rule)
    mine = sorted(d['work'], key=lambda w: (w['count'], w.get('last', ''), -KINDS.index(w['type'])))[-1]['type']
    s = page().replace("'@@tape@@'", "''").replace('@@card@@', look(mine)).replace('@@pack@@', 'data:image/webp;base64,' + b64(at('site', 'art', 'pack.webp')))
    s = s.replace('<html lang="th">', '<html lang="%s">' % d['lang'])
    s = s.replace('@@data@@', json.dumps(d, ensure_ascii=False, indent=1).replace('<', '\\u003c'))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print('%s: ready, %d KB' % (out, len(s.encode()) // 1024))  # the class stays a surprise


def web(tag):
    """site/web/aura.js is the whole page without data, site/web/1.js to 10.js are the cards. See src/js/web.js."""
    s = page()
    cut = lambda a, b: s[s.index(a) + len(a):s.index(b, s.index(a))]
    app = s[s.rindex('<script>') + 8:s.rindex('</script>')]
    app = app.replace('LOOK=/*card*/@@card@@,', '').replace("D=JSON.parse($('data').textContent),", '')
    app = app.replace("'@@pack@@'", "BASE+'../art/pack.webp'")  # the same file the first page has already fetched
    app = app.replace("'@@tape@@'", "BASE+'reel.aac'")  # the sound of the film, the same for everyone: python3 check.py --tape
    assert '@@' not in app and 'LOGO=' in app
    words = {}
    for l in ('th', 'en'):
        d = json.loads(text(at('data', 'sample.%s.json' % l)))
        words[l] = {k: d[k] for k in ('words', 'types', 'credit')}
        words[l]['say'] = json.loads(text(at('src', 'web.json')))[l]
    js = lambda v: json.dumps(v, ensure_ascii=False)
    out = text(at('src', 'js', 'web.js')).replace('@@@tag@@', '@' + tag)
    for k, v in (('kinds', js(KINDS)), ('words', js(words)), ('css', js(cut('<style>', '</style>'))),
                 ('body', js(cut('<body>', '<script>'))), ('app', app)):
        out = out.replace('@@%s@@' % k, v)
    os.makedirs(at('site', 'web'), exist_ok=True)
    open(at('site', 'web', 'aura.js'), 'w', encoding='utf-8').write(out)
    for i, k in enumerate(KINDS):
        open(at('site', 'web', '%d.js' % (i + 1)), 'w', encoding='utf-8').write('AURA_CARD(%s)' % look(k))
    print('site/web/: ready, falls back to %s, aura.js is %d KB' % (tag, len(out.encode()) // 1024))


def start(lang):
    d = json.loads(text(at('data', 'sample.%s.json' % lang)))
    out = at('data', 'me.json')
    if os.path.exists(out):
        sys.exit(out + ' is there already')
    # an example of every kind of page stands in the middle: keep the few that suit the person, delete the others
    ends = {p['page']: p for p in d['pages']}
    d['pages'] = [ends['cover']] + json.loads(text(at('data', 'stock.%s.json' % lang))) + [ends[k] for k in ('tease', 'aura', 'summary')]
    json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    d['types'] = '(in the file, not shown: the class names are a surprise)'
    d.pop('words')
    print(json.dumps(d, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--start' and sys.argv[2] in ('th', 'en'):
        sys.exit(start(sys.argv[2]))
    if len(sys.argv) == 3 and sys.argv[1] == '--web':
        sys.exit(web(sys.argv[2]))
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
