#!/usr/bin/env python3
"""List the titles and dates of a year of chats, so that they can be counted.

  python3 titles.py --find                       which places are there? looks at file names only
  python3 titles.py 2026 PLACE [...]             -> data/titles.tsv (date, place, title)

  python3 titles.py --count data/sorted.tsv [WORD ...]
                                                 every number of the list after sorting (date, kind, title),
                                                 how many titles hold each WORD, and a set of pages for this person

PLACE is claude-code, codex or gemini-cli, or an export: its .zip as it is, or the unzipped folder.

The exports are those of Claude and of ChatGPT. The other three are the sessions those tools keep
on this machine. It takes titles and dates only. A session without a title gets the name of its folder;
add --first-line to take the first 80 characters of its first message instead.
Nothing leaves this machine.
"""
import collections, datetime as dt, hashlib, io, json, os, pathlib, random, re, sys, zipfile

home = pathlib.Path.home()
TOOLS = {  # place: its folder, the names of its files, what it keeps by default
    'claude-code': (pathlib.Path(os.environ.get('CLAUDE_CONFIG_DIR') or home / '.claude') / 'projects', '*/*.jsonl', 'keeps about 30 days by default'),
    'codex': (pathlib.Path(os.environ.get('CODEX_HOME') or home / '.codex'), '*sessions/**/rollout-*.jsonl', ''),
    'gemini-cli': (home / '.gemini' / 'tmp', '*/chats/session-*.json*', 'keeps about 30 days by default'),
}
FIRST, SKIP = False, []


def day(v):
    try:
        t = dt.datetime.fromtimestamp(float(v)) if not isinstance(v, str) or v.replace('.', '').isdigit() \
            else dt.datetime.fromisoformat(v.replace('Z', '+00:00')).astimezone()
        return t.date()
    except (TypeError, ValueError, OSError, OverflowError):
        return None


def words(c):
    """the text of a message, whichever of the usual shapes it has"""
    if isinstance(c, list):
        c = ' '.join(words(x) for x in c)
    elif isinstance(c, dict):
        c = c.get('text') or ''
    return c if isinstance(c, str) else ''


last = lambda path: re.split(r'[\\/]', path.rstrip('\\/'))[-1]


def name(title, folder, first):
    first = ' '.join(re.sub(r'<[^>]+>', ' ', first or '').split())
    return title or (first[:80] if FIRST and first else f'(no title, folder {folder or "?"})')


def records(p):
    """the lines of a session that can hold a date, a title or the first message"""
    said = False
    with p.open(encoding='utf-8', errors='replace') as f:
        for i, line in enumerate(f):
            user = not said and '"user' in line
            if i and not user and not re.search(r'"(aiTitle|customTitle|summary)"', line):
                continue
            try:
                m = json.loads(line)
            except ValueError:
                continue
            if isinstance(m, dict):
                said = said or user and i > 0
                yield m


def export(data):
    """conversations.json of Claude (name, created_at) or ChatGPT (title, create_time)"""
    rows = data if isinstance(data, list) else data.get('conversations', [data]) if isinstance(data, dict) else []
    for c in rows:
        if isinstance(c, dict) and 'created_at' in c:
            yield day(c['created_at']), 'claude', c.get('name'), c.get('uuid')
        elif isinstance(c, dict) and 'create_time' in c:
            yield day(c['create_time']), 'chatgpt', c.get('title'), c.get('conversation_id') or c.get('id')


def claude_code(p):
    date = title = said = cwd = None
    for m in records(p):
        if m.get('isSidechain'):
            return
        date, cwd = date or day(m.get('timestamp')), cwd or m.get('cwd')
        title = m.get('customTitle') or m.get('aiTitle') or (m.get('type') == 'summary' and m.get('summary')) or title
        if m.get('type') == 'user' and not m.get('isMeta'):
            said = said or words((m.get('message') or {}).get('content'))
    if date:
        yield date, 'claude-code', name(title, last(cwd or p.parent.name), said), p.stem


def codex(p, names={}):
    index = next((q / 'session_index.jsonl' for q in p.parents if (q / 'session_index.jsonl').exists()), None)
    if index and index not in names:
        names[index] = {}
        for line in index.open(encoding='utf-8', errors='replace'):
            try:
                m = json.loads(line)
                names[index][m['id']] = m['thread_name']
            except (ValueError, KeyError, TypeError):
                pass
    head, said = {}, None
    for m in records(p):
        x = m.get('payload') if isinstance(m.get('payload'), dict) else {}
        if m.get('type') == 'session_meta':
            head = head or x
        elif x.get('type') == 'user_message':
            said = said or words(x.get('message'))
    helper = isinstance(head.get('source'), dict) or head.get('thread_source') in ('subagent', 'guardian_review', 'memory_consolidation')
    if helper:
        SKIP.append(p)
    elif head:
        key = head.get('id') or p.stem
        yield day(head.get('timestamp')), 'codex', name(names.get(index, {}).get(key), last(head.get('cwd') or ''), said), key


def gemini_cli(p):
    head, title, said = {}, None, None
    rows = [json.loads(p.read_text('utf-8'))] if p.suffix == '.json' else records(p)
    for m in rows:
        head = head or m
        title = m.get('summary') or (m.get('$set') or {}).get('summary') or title
        for x in m.get('messages') or [m]:
            if isinstance(x, dict) and x.get('type') == 'user':
                said = said or words(x.get('content'))
    if head.get('startTime') and head.get('kind') != 'subagent':
        yield day(head['startTime']), 'gemini-cli', name(title, p.parent.parent.name[:12], said), head.get('sessionId')


def read(p):
    if p.is_dir():
        for f in sorted(p.rglob('*')):
            if f.is_file() and (f.suffix == '.zip' or f.name.startswith('conversations')):
                yield from read(f)
        return
    try:
        if p.suffix == '.zip':
            with zipfile.ZipFile(p) as z:
                for n in z.namelist():
                    if pathlib.PurePath(n).name.startswith('conversations') and n.endswith('.json'):
                        yield from export(json.load(io.TextIOWrapper(z.open(n), 'utf-8')))
                    elif n.endswith('.zip'):
                        print('there is a zip inside', p.name, '- unzip it and give me the folder')
        elif p.suffix == '.json':
            yield from export(json.loads(p.read_text('utf-8')))
        else:
            print(f'skipped, not an export: {p}')
    except (ValueError, OSError, zipfile.BadZipFile) as e:
        print(f'skipped, could not read {p}: {type(e).__name__}')


def sessions(place):
    root, pat, _ = TOOLS[place]
    one, bad = {'claude-code': claude_code, 'codex': codex, 'gemini-cli': gemini_cli}[place], 0
    for f in sorted(root.glob(pat)):
        try:
            yield from one(f)
        except (ValueError, OSError, AttributeError, TypeError):
            bad += 1
    if bad:
        print(f'{place}: {bad} files could not be read')


def find():
    print('Found, by file names alone. Nothing has been opened.')
    n = 0
    for place, (root, pat, note) in TOOLS.items():
        files = [f for f in root.glob(pat) if f.is_file()] if root.exists() else []
        if files:
            n += 1
            t = [dt.date.fromtimestamp(f.stat().st_mtime) for f in files]
            print(f'  {place}: {len(files)} sessions, last used {min(t)} to {max(t)}{", " + note if note else ""}\n    {root}')
    for d in (home / 'Downloads', home / 'OneDrive' / 'Downloads'):
        for f in sorted(d.glob('*.zip')) if d.exists() else []:
            # data-....zip is Claude's name for an export; ChatGPT's is a long code with a date in it
            if re.match(r'data-.*\d', f.name) or re.match(r'[0-9a-f]{32,}-\d{4}-\d\d-\d\d', f.name) or re.search(r'chatgpt|claude|conversations', f.name, re.I):
                n += 1
                print(f'  maybe a chat export, saved {dt.date.fromtimestamp(f.stat().st_mtime)}\n    {f}')
    if (home / '.gemini' / 'antigravity').exists():
        print('  Antigravity is here too, but its conversations cannot be read yet.')
    if not n:
        print('  nothing')


def pages(rows, months, run):
    """a set and an order that come from this person's own list, so two people hardly get the same"""
    r = random.Random(hashlib.sha256(repr(rows).encode()).hexdigest())
    kinds, full = len({x[1] for x in rows}), sum(n > 0 for n in months) >= 10
    top = sorted(months)[-3:]
    head = [x for x, ok in (('level', len(rows) >= 40), ('bill', kinds > 2), ('race', kinds > 2)) if ok] or ['bill']
    when = [x for x, ok in (('weather', full), ('guess', full and top[2] > top[1] > top[0]), ('streak', full and run > 4), ('shift', True), ('ends', full)) if ok]
    what, self_ = ['built', 'series', 'climb', 'words', 'gacha'], ['taste', 'habits']
    if run >= 10 and 'streak' in when:
        when.remove('streak')
        r.shuffle(when)
        when.insert(0, 'streak')
    else:
        r.shuffle(when)
    r.shuffle(what), r.shuffle(self_)
    a, b = when[:2], what[:2] + self_[:1]
    r.shuffle(a), r.shuffle(b)
    mid = [b[0], a[0], b[1], a[-1] if len(a) > 1 else what[2], b[2]] if r.random() < .5 else [a[0], b[0], b[1], a[-1] if len(a) > 1 else what[2], b[2]]
    return [r.choice(head)] + mid, [x for x in when[2:] + what[2:] + self_[1:] if x not in mid]


def count(p, find=()):
    rows = [x.split('\t') for x in pathlib.Path(p).read_text('utf-8').splitlines() if x.strip()]
    days = sorted({dt.date.fromisoformat(r[0]) for r in rows})
    by, kinds = collections.Counter(r[0][5:7] for r in rows), collections.Counter(r[1] for r in rows)
    print(len(rows), 'jobs:', ' '.join(f'{k}:{n}' for k, n in kinds.most_common()))
    print('last day of each kind:', ' '.join(f'{k}:{max(r[0] for r in rows if r[1] == k)}' for k in kinds))
    print('months:', [by[f'{m:02}'] for m in range(1, 13)])
    best = run = days[:1]
    for a, b in zip(days, days[1:]):
        run = run + [b] if (b - a).days == 1 else [b]
        best = max(best, run, key=len)
    print(f'days with a job: {len(days)}, longest run: {len(best)}, {best[0]} to {best[-1]}')
    rows.sort()
    print(f'first: {rows[0][0]} {rows[0][-1]}\nlast: {rows[-1][0]} {rows[-1][-1]}\ndays between them: {(days[-1] - days[0]).days}')
    print('laps for "race":', json.dumps({k: [sum(r[1] == k and r[0][5:7] == f'{m:02}' for r in rows) for m in range(1, 13)] for k, _ in kinds.most_common(6)}))
    for w in find:
        hit = [r for r in rows if w.lower() in r[-1].lower()]
        print(f'"{w}": {len(hit)} titles in {len({r[0][5:7] for r in hit})} months')
    a, b = pages(rows, [by[f'{m:02}'] for m in range(1, 13)], len(best))
    print('pages for this person, in this order:', ', '.join(a), '\n  in reserve, when the titles do not support one of them:', ', '.join(b))


def main():
    global FIRST
    a = [x for x in sys.argv[1:] if x != '--first-line']
    FIRST = len(a) < len(sys.argv) - 1
    if a == ['--find']:
        return find()
    if len(a) > 1 and a[0] == '--count':
        return count(a[1], a[2:])
    if len(a) < 2 or not a[0].isdigit():
        sys.exit(__doc__)
    year, seen, rows = int(a[0]), set(), []
    for x in a[1:]:
        p = pathlib.Path(x).expanduser()
        if x not in TOOLS and not p.exists():
            print(f'skipped, not found: {p}')
            continue
        for d, src, title, key in sessions(x) if x in TOOLS else read(p):
            if d and d.year == year and (src, key) not in seen:
                if key:
                    seen.add((src, key))
                rows.append((d.isoformat(), src, ' '.join((title or '(no title)').split())))
    rows.sort()
    out = pathlib.Path(__file__).resolve().parent / 'data' / 'titles.tsv'
    out.parent.mkdir(exist_ok=True)
    out.write_text(''.join('\t'.join(r) + '\n' for r in rows), 'utf-8')
    by = collections.Counter(r[0][5:7] for r in rows)
    print(f'{len(rows)} chats in {year} -> {out}')
    print('by month, before you leave anything out:', ' '.join(f'{m:02}:{by[f"{m:02}"]}' for m in range(1, 13)))
    for place in sorted({r[1] for r in rows}):
        d = [r[0] for r in rows if r[1] == place]
        print(f'  {place}: {len(d)}, from {d[0]} to {d[-1]}')
    if SKIP:
        print(f'  skipped {len(SKIP)} sessions of helper agents')
    bare = sum(r[2].startswith('(no title') for r in rows)
    if bare:
        print(f'{bare} have no title. Their first lines come with --first-line.')
    if not rows:
        print('Nothing from that year was found. Is this the right file, and is the year right?')


if __name__ == '__main__':
    main()
