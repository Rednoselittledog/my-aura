---
name: my-aura
description: Makes a tap-through story recap of what one person did with their AI in a year, ending in a card of their class. Use when someone asks for a recap, "รีแคป", wrapped, year in review or "My Aura" of their work with AI.
---

# My Aura

You write one JSON file, `build.py` turns it into one HTML page. Work in the person's own language, everything they read included. There is no language switch.

**The class is a surprise.** Until they have torn the pack themselves, never tell the person which class or card they get, what the other classes are called, or show a picture of the card. Do not hint at it either.

## 0. Start

- You need to download files, run Python 3.11 or newer and save files for the person. If you can't, say so now, in one sentence, and tell them what can: a coding agent on their computer, such as Claude Code, Codex, Gemini CLI or Antigravity. Don't draw an imitation instead.
- If you can run Python but not download, as in a chat app with its own sandbox, ask them to attach the ZIP of this folder (**Code**, then **Download ZIP**) and their export, and hand back the finished page as a file.
- If you are reading this on the web, get the whole folder first: `git clone --depth 1 https://github.com/Rednoselittledog/my-aura`, or without git unpack `https://github.com/Rednoselittledog/my-aura/archive/refs/heads/main.zip`. Work inside that folder.
- The year is the one they name. If they say "this year", take it from today's date; in January, ask whether they mean the year that just ended.

## 1. Collect

Find the history yourself. Do these in order and stop when you have enough.

1. **A tool of yours that lists past chats.** If you have one, it is a place to offer, with every title and date of the year. A tool or memory that only recalls some chats is good for what they made, never for counting.
2. **This computer.** This looks at file names only and opens nothing:

   ```bash
   python3 titles.py --find
   ```

   It knows Claude Code, Codex, Gemini CLI, and exports of Claude or ChatGPT in Downloads. Other tools, Antigravity among them, can't be read yet: say so if they use one.
3. **A setting that is off.** If your own app can read past chats and that is switched off, ask whether they want it on. On a yes, show them where, step by step, and let them press it. Never change a setting yourself. On a no, go on without it. Menus move, so look at the app's own help page first if you can. As of 30 December 2026:
   - Claude (paid plans): Settings > Your Claude > **Search and reference chats**. On a phone: Settings > Capabilities.
   - ChatGPT: Settings > Personalization > Memory > **Reference chat history**. It recalls, it does not list, so the counts need an export.
   - Gemini: Settings > Personal Intelligence > **Memory**, with Keep Activity on. It recalls too.
4. **An export.** Offer it when what you found covers only part of the year. Claude: on a computer, Settings > Privacy > Export data. ChatGPT: Settings > Data controls > Export data. The link comes by email.
5. **The person.** They can tell you the numbers: how many jobs of each kind and how they spread over the months. Use exactly what they say.

**Ask once before you open anything.** In one message, in plain words: which places you found, that you take only titles and dates, and that the titles go through you, the AI. In the same message ask:

- may you read the first line of a chat that has no title
- the name for the card
- what they finished this year, and how many parts it has if it is a set
- what they would show a friend
- two things they like and two they dislike in how things look
- one or two things they kept doing this year, and what came of it
- anything to leave out

Then wait for their yes, and read only the places they said yes to. Name each export by the full path that `--find` printed, never a whole folder or `*.zip`:

```bash
python3 titles.py 2026 claude-code codex gemini-cli path/to/export.zip
```

It writes `data/titles.tsv` (date, place, title) and prints the months before anything is left out, so count them again after sorting. If they allowed first lines, add `--first-line`. It works for the three coding tools, not for exports. Sessions of helper agents are skipped, so a count can be lower than `--find` said.

**Say how much of the year you have.** The script prints the first and last date of each place. Claude Code and Gemini CLI keep about 30 days unless told otherwise. If months are missing, tell them, offer an export, and if they go on without it, name the real span on the `cover` line and don't call it a whole year. When one place covers the year and another only a month, it is still a year: just tell them which place is short. Chats inside a ChatGPT project that keeps its own memory don't show up in recall, so say that too if you relied on it.

Then sort:

- Give every line one kind, and keep your list in `data/` so the person can check it.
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
- `months` on `summary`: twelve counts. They add up to the same total as `work`. If they can't say, leave `months` and `monthsTitle` out.
- `things` on `built`: `type` is the kind that made it. `icon`: `doc` text, `calendar` plans and sheets, `layers` a site, app or set, `clap` film or story, `hand` something to tap or try, `brush` a picture or sign. For `habits`: `again` did it over, `lock` made a rule, `rest` stopped and came back.
- Longest that sits well, for one line, not counting Thai marks above and below: page title 16, phase line 20, thing name 16, thing text 22, habit name 18, habit line 21, taste 18, fact label 14.

## 4. Build and look

Before you build, show the person the counts of each kind and the words of the pages, without `types`, and wait for their OK. Show them again if they change.

```bash
python3 build.py data/me.json out/index.html
```

If you downloaded this folder into another one, say the full path of the page, so they can find it.

Then open the page at phone size (about 411 x 750). A tap on the right half goes on, the pack opens with a slide along its dashed line. Check on every page that no text is cut or covered, the card too, but say only that it looks right. If you cannot open a browser, ask them to look. Never upload or post it for them.
