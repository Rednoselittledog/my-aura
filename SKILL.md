---
name: my-aura
description: Makes a tap-through story recap of what one person did with their AI in a year, ending in a card of their class. Use when someone asks for a recap, wrapped, year in review or "My Aura" of their work with AI.
---

# My Aura

You write one JSON file, `build.py` turns it into one HTML page. Work in the person's own language, everything they read included. There is no language switch.

**The class is a surprise.** Until they have torn the pack themselves, never tell the person which class or card they get, what the other classes are called, or show a picture of the card. Do not hint at it either.

## 1. Collect

- Ask first, all in one message: the name for the card, which places you may look at, what they finished this year, what they would show a friend, two things they like and two they dislike in how things look, and anything to leave out.
- Places can be: a data export of Claude or ChatGPT, Claude Code sessions, project folders, git log, notes. Use only those.
- For chats, get the titles and dates of the year. It reads the export `.zip` as it is, or a folder of exports. Add `~/.claude/projects` at the end only if they allowed Claude Code sessions:

  ```bash
  python3 titles.py 2026 path/to/export.zip
  ```

  It writes `data/titles.tsv` (date, place, title) and prints the count of each month before anything is left out, so count the months again after sorting. Read that file, give every line one kind, and keep your list in `data/` so the person can check it.
- No export yet? Say how to get one (README, step 2), or let them tell you the numbers themselves. Claude Code alone keeps about 30 days, so never call that a whole year.
- Titles and dates are enough for counting. Open a chat only if they say so.
- One chat counts as one job, a follow-up chat too. Give it one kind, by what it was for. Between two kinds, take the one that says what they got out of it: to know a thing once is `ask`, to be able to do it is `learn`.

| kind | what it was for |
|---|---|
| `code` | apps, sites, tools |
| `design` | pictures, logos, looks |
| `story` | drama, clips, fiction |
| `content` | posts, marketing |
| `game` | games |
| `ask` | an answer was all they wanted |
| `study` | research with data or papers |
| `system` | organising work, notes, automations |
| `learn` | lessons, practice |
| `write` | documents, translation |

**Leave out completely:** health, money, job hunting, relationships, immigration, clients, and what is about other people. Say how many you left out and how many you could not sort.

**Every number is counted, or told by the person.** Never estimate one to fill a page. No number, no page. A title that says nothing goes to "could not sort", not to a guess.

## 2. Choose the pages

Always first `cover`; always last `tease`, `aura`, `summary`, in that order. In between choose 3 to 6 that suit this person. A page with less than the smallest amount below is not shown. They are a stock to pick from, not a list to complete.

| page | shows | good when |
|---|---|---|
| `level` | the count, split into kinds | it is bigger than they would guess |
| `shift` | 2 to 4 dated phases | they moved from one thing to another |
| `built` | 4 or 6 things that exist now, as they told you | they forget how much is finished |
| `series` | 1 to 4 sets, 6 to 20 parts in all | they finished something long |
| `taste` | 2 or 3 likes and as many dislikes | they design or edit |
| `habits` | 2 or 3 things they did, and what happened: ask them, titles do not tell | something came back again and again |

- `intro` on a page adds a short teasing line before it. Use `\n` to break it.
- Put lively pages (`cover`, `level`, `tease`) between quiet ones.
- In `habits`, describe acts, never character.
- In `shift`, the kind of a phase is the one that stands out there against the rest of the year. If none does, leave the page out.

## 3. Write `data/me.json`

Copy `data/sample.en.json` or `data/sample.th.json` with a command, without printing it, because `types` holds the class names. Then change `lang`, `name`, `year`, `per`, `work` and `pages`: all of that is made up. Keep `types`, `words` and `credit` as they are, unless you write in another language; then translate `types` and `words`. Leave `music` and `make` empty.

- `work`: `type`, `count`, and `last` (YYYY-MM-DD, settles a tie). The biggest kind decides the card.
- `per`: one little figure stands for this many jobs. Aim for 40 to 80 figures.
- `types`: four texts for each of the ten kinds: class name, long label, short label, two lines for the card.
- `facts` on `summary`: three at most.
- `months` on `summary`: twelve counts. They add up to the same total as `work`.
- `things` on `built`: `type` is the kind that made it. `icon`: `doc` text, `calendar` plans and sheets, `layers` a site, app or set, `clap` film or story, `hand` made by hand, `brush` a picture or sign. For `habits`: `again` did it over, `lock` made a rule, `rest` stopped and came back.
- Longest that sits well, for one line, not counting Thai marks above and below: page title 16, phase line 20, thing name 16, thing text 22, habit name 18, habit line 21, taste 18, fact label 14.

## 4. Build and look

```bash
python3 build.py data/me.json out/index.html
```

Show the person the counts of each kind and the words of the pages before you build, and again if they change. Leave out `types`. Then open the page at phone size (about 411 x 750). A tap on the right half goes on, the pack opens with a slide along its dashed line. Check on every page that no text is cut or covered, the card too, but say only that it looks right. If you cannot open a browser, ask them to look. Never upload or post it for them.
