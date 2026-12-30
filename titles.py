#!/usr/bin/env python3
"""List the titles and dates of a year of chats, so that they can be counted.

  python3 titles.py 2026 FILE_OR_FOLDER [...]   -> data/titles.tsv

Reads the data export of Claude and of ChatGPT (the .zip as it is, or unzipped),
and the sessions Claude Code keeps in ~/.claude/projects.
Takes titles and dates only. Nothing leaves your machine.
"""
import collections, datetime as dt, io, json, pathlib, sys, zipfile


def day(v):
    try:
        t = dt.datetime.fromtimestamp(float(v)) if not isinstance(v, str) or v.replace('.', '').isdigit() \
            else dt.datetime.fromisoformat(v.replace('Z', '+00:00')).astimezone()
        return t.date()
    except (TypeError, ValueError, OSError):
        return None


def export(data, where):
    """conversations.json of Claude (name, created_at) or ChatGPT (title, create_time)."""
    rows = data if isinstance(data, list) else data.get('conversations', [data]) if isinstance(data, dict) else []
    for c in rows:
        if not isinstance(c, dict):
            continue
        if 'created_at' in c:
            yield day(c['created_at']), 'claude', c.get('name'), c.get('uuid')
        elif 'create_time' in c:
            yield day(c['create_time']), 'chatgpt', c.get('title'), c.get('conversation_id') or c.get('id')


def session(lines, path):
    """one Claude Code session: its first date, and its title or else its folder"""
    first = title = None
    for line in lines:
        try:
            m = json.loads(line)
        except ValueError:
            continue
        if not isinstance(m, dict) or m.get('isSidechain'):
            continue
        first = first or m.get('timestamp')
        title = m.get('customTitle') or m.get('aiTitle') or m.get('summary') or title
    if first:
        yield day(first), 'claude-code', title or f'(no title, folder {path.parent.name})', path.stem


def read(p):
    if p.is_dir():
        for f in sorted(p.rglob('*')):
            if f.is_file() and (f.suffix in ('.zip', '.jsonl') or f.name.startswith('conversations')) and 'subagents' not in f.parts:
                yield from read(f)
    elif p.suffix == '.zip':
        with zipfile.ZipFile(p) as z:
            for n in z.namelist():
                if pathlib.PurePath(n).name.startswith('conversations') and n.endswith('.json'):
                    yield from export(json.load(io.TextIOWrapper(z.open(n), 'utf-8')), n)
                elif n.endswith('.zip'):
                    print('  there is a zip inside', p.name, '- unzip it and give me the folder')
    elif p.suffix == '.jsonl':
        with p.open(encoding='utf-8', errors='replace') as f:
            yield from session(f, p)
    elif p.suffix == '.json':
        yield from export(json.loads(p.read_text('utf-8')), p.name)


def main():
    if len(sys.argv) < 3 or not sys.argv[1].isdigit():
        sys.exit(__doc__)
    year, seen, rows = int(sys.argv[1]), set(), []
    for a in sys.argv[2:]:
        p = pathlib.Path(a).expanduser()
        if not p.exists():
            print(f'skipped, not found: {p}')
            continue
        for d, src, title, key in read(p):
            if d and d.year == year and (src, key) not in seen:
                if key:
                    seen.add((src, key))
                rows.append((d.isoformat(), src, ' '.join((title or '(no title)').split())))
    rows.sort()
    out = pathlib.Path(__file__).parent / 'data' / 'titles.tsv'
    out.parent.mkdir(exist_ok=True)
    out.write_text(''.join('\t'.join(r) + '\n' for r in rows), 'utf-8')
    by = collections.Counter(r[0][5:7] for r in rows)
    print(f'{len(rows)} chats in {year} -> {out}')
    print('by month, before you leave anything out:', ' '.join(f'{m:02}:{by[f"{m:02}"]}' for m in range(1, 13)))
    print('by place:', dict(collections.Counter(r[1] for r in rows)))
    if not rows:
        print('Nothing from that year was found. Is this the export file, and is the year right?')


if __name__ == '__main__':
    main()
