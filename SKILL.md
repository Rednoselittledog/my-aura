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

**You do the work, not the person.** Look for the history yourself, ask one short message, then make a draft they can correct.

Look, without opening anything yet:

- **This app.** Do you have a tool that lists or searches past chats? Don't call it yet. If the app has such a setting and it is off, see "A setting that is off" below.
- **This computer**, if you have one. This reads file names only:

  ```bash
  python3 titles.py --find
  ```

  It knows Claude Code, Codex, Gemini CLI, and exports of Claude or ChatGPT in Downloads. Antigravity can't be read yet.

**Then ask, in one message of a few lines, two questions at most:**

1. May I read the chat titles and dates in these places? Name what you found. For coding tools say "or the first line, where a chat has no title". If the chat tool also returns what was said in the chats, tell them so here.
2. Which name goes on the card? Offer the one you already know. If you know none, ask.

One more line, not a question: an export makes the count more complete (Claude: Settings > Privacy > Export data on a computer. ChatGPT: Settings > Data controls > Export data). Ask nothing else, now or later: no list of achievements, tastes or things to leave out. You work those out in step 2. For example:

> เจอแชทของคุณในแอปนี้ กับ Claude Code ในเครื่อง ขออ่านชื่อแชทกับวันที่ของปีนี้ได้ไหม ถ้าแชทไหนไม่มีชื่อจะดูบรรทัดแรกแทน (เครื่องมือของแอปนี้ส่งเนื้อหาแชทมาด้วย ฉันจะใช้แค่ชื่อกับวันที่) แล้วบนการ์ดใช้ชื่อ "ปุ้ย" เลยไหม
> ถ้าอยากให้ครบทั้งปี แนบไฟล์ export มาด้วยได้

Wait for the yes. Before it, open nothing and call no tool that returns chats. After it, read only the places they agreed to, every page of the list back to January:

```bash
python3 titles.py 2026 claude-code codex gemini-cli path/to/export.zip --first-line
```

Give an export by the full path that `--find` printed, never a whole folder or `*.zip`. The script writes `data/titles.tsv` (date, place, title), prints the months and the first and last date of each place. Helper sessions are skipped. From a chat tool, write the same three columns yourself.

**Say how much of the year you have**, in the draft. Claude Code and Gemini CLI keep about 30 days by default. If no place covers the year, name the real span on the `cover` line and don't call it a whole year. Chats inside projects may be missing from a chat tool.

**Nothing found, or a no?** Say so in one line and let them tell you: roughly which kinds of jobs, how many of each, and in which months. Use exactly the numbers they say.

**A setting that is off.** Ask whether they want it on. On a yes, show them where, step by step, and let them press it. Never change a setting yourself. On a no, go on without it. Menus move, so look at the app's own help page first if you can. As of 30 December 2026: Claude (paid plans): Settings > Your Claude > **Search and reference chats**, on a phone Settings > Capabilities. ChatGPT: Settings > Personalization > Memory > **Reference chat history**. Gemini: Settings > Personal Intelligence > **Memory**, with Keep Activity on. The last two only recall some chats, so they can't give a count.

Then sort:

- Give every line one kind, and keep your list in `data/`.
- Titles and dates are enough. Open a chat only if they say so.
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

Always first `cover`; always last `tease`, `aura`, `summary`, in that order. In between choose 3 to 6 that suit this person, from what the titles show. A page with less than the smallest amount below is not shown. They are a stock to pick from, not a list to complete.

| page | shows | good when |
|---|---|---|
| `level` | the count, split into kinds | it is bigger than they would guess |
| `shift` | 2 to 4 dated phases | they moved from one thing to another |
| `built` | 4 or 6 things that exist now: a name that comes back over weeks, or a title that says it is done | they forget how much is finished |
| `series` | 1 to 4 sets, 6 to 20 parts in all | they finished something long |
| `taste` | 2 or 3 likes and as many dislikes, from their own corrections or what you already know of them. Titles alone rarely tell: then leave it out | they design or edit |
| `habits` | 2 or 3 things they did again and again, and what happened | the same work comes back in the titles |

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

Show a short draft first: the count and span, what you left out, and one line for each page with its words. Leave out `types`. Say which lines are your guess from the titles, such as what is finished, and that they can fix any of it or just say OK. Then wait for the answer. If they change something, change it and build; don't ask again.

```bash
python3 build.py data/me.json out/index.html
```

If you downloaded this folder into another one, say the full path of the page, so they can find it.

Then open the page at phone size (about 411 x 750). A tap on the right half goes on, the pack opens with a slide along its dashed line. Check on every page that no text is cut or covered, the card too, but say only that it looks right. If you cannot open a browser, ask them to look. Never upload or post it for them.
