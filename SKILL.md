---
name: my-aura
description: Makes a tap-through story recap of what one person did with their AI in a year, ending in a card of their class. Use when someone asks for a recap, "รีแคป", wrapped, year in review or "My Aura" of their work with AI.
---

# My Aura

You write one JSON file, `build.py` turns it into one HTML page. Work in the person's own language, everything they read included. There is no language switch.

**Which language?** Don't ask. The first of these that you have: one they named; the one their own messages and chat titles are mostly in; the one your memory or the app has for them; the one they answer you in. A prompt they pasted is in English for every AI to read, so it says nothing about their language. Until you have read their chats, write to them in your memory's language for them. If all you have is the app's language, put your question in that language and, under it, in the language of the country they are in, if you can see it. After that, everything you say and the whole page are in the language of their chats. Only when nothing at all shows it, put the language into the one question you ask.

**The class is a surprise.** Until they have torn the pack themselves, never tell the person which class or card they get, what the other classes are called, or show a picture of the card. Do not hint at it either.

## 0. Start

- You need to download files, run Python 3.11 or newer and save files for the person. If you can't, say so now, in one sentence, and tell them what can: a coding agent on their computer, such as Claude Code, Codex, Gemini CLI or Antigravity. Don't draw an imitation instead.
- If you can run Python but not download, as in a chat app with its own sandbox, ask them to attach the ZIP of this folder (**Code**, then **Download ZIP**) and their export, and hand back the finished page as a file.
- If you are reading this on the web, get the whole folder first: `git clone --depth 1 https://github.com/Rednoselittledog/my-aura`, or without git unpack `https://github.com/Rednoselittledog/my-aura/archive/refs/heads/main.zip`. Work inside that folder.
- The year is the one they name. If they say "this year", take it from today's date; in January, take the year that just ended.

## 1. Collect

**One question, then the finished page.** The only thing you ask is whether you may read. Everything else you find out yourself from the titles: what they did, finished, kept coming back to. Never ask them what they did this year, what they like, which name to use or what to leave out, and never show a draft, the counts or the words before the page. That spoils the surprise.

**Where you run decides what you read.** Pick one, and open nothing yet:

- **A chat app** (Claude, ChatGPT or Gemini on a phone, on the web or as a desktop app): this app's own chats and nothing else, also when the app can reach the person's computer. Don't run `--find`, don't look in folders, and don't name or offer other AIs. Do you have a tool that lists or searches past chats? Don't call it yet. If the app has such a setting and it is off, see "A setting that is off" below.
- **A coding agent on their computer** (Claude Code, Codex, Gemini CLI, Antigravity), or a chat app when they asked in their own words for the history on their computer. This reads file names only:

  ```bash
  python3 titles.py --find
  ```

  It knows Claude Code, Codex, Gemini CLI, and exports of Claude or ChatGPT in Downloads. Antigravity can't be read yet.

**Then ask, in one short line.** People don't want to read much. Say that you read their chats and what you use, and nothing else: not how it works, what is left out, an export or an offer. If the chat tool also returns what was said in the chats, or you can't tell, say so in the same line.

> ขออ่านแชทเก่าในแอปนี้ได้ไหม ใช้แค่ชื่อกับวันที่ แต่ฉันจะเห็นเนื้อหาบางส่วนด้วย

On their computer, name the places you found:

> ขออ่านประวัติ Claude Code กับ Codex ในคอมนี้ได้ไหม ใช้แค่ชื่องานกับวันที่

Wait for the yes. Before it, open nothing and call no tool that returns chats, not even to try it. After it, read only the places they agreed to, every page of the list back to January, and go on to the finished page without stopping:

```bash
python3 titles.py 2026 claude-code codex gemini-cli path/to/export.zip --first-line
```

Give an export by the full path that `--find` printed, never a whole folder or `*.zip`. The script writes `data/titles.tsv` (date, place, title), prints the months and the first and last date of each place. Helper sessions are skipped. From a chat tool, write the same three columns yourself, tabs between them, the date as YYYY-MM-DD. If it gives only the time of the last message, use that.

**A chat tool that slows you down.** Many give only some pages at once and then make you wait. So don't read from the newest back: ask first for the newest page, then for pages spread over the year (the end of June, March, September, then the other months), then fill in between, and drop doubles. At the first refusal stop calling, wait once as long as it says, try the rest, then go on with what you have. When months are thin or missing, say on the `cover` which part of the year it is, or "บางช่วงของปี 2026" (parts of 2026) when there are holes, leave out `months`, `monthsTitle`, a busiest month, `laps`, `guess`, `streak`, `weather`, `ends` and `shift`, and say at the end, in one short line, that you could read only part of the year.

**Know how much of the year you have.** Claude Code and Gemini CLI keep about 30 days by default. If no place covers the year, name the real span on the `cover` line and don't call it a whole year. If one place covers it and another is short, it is still a year.

**The name on the card** is the one you already know them by. If you know none, write `ฉัน`, or `Me`, and let the `cover` line say "your year" (ปีนี้ของคุณกับ AI).

**No history anywhere, or a no?** Only then may you ask for more. In a chat app with no tool for past chats, don't ask whether you may read: say this one line and nothing else: "Type 2 or 3 things you used AI for this year." Each one is one job. Then put the things themselves on a `built` page with `"few": 1` and the kind as `text`, leave out every page and number that needs dates or more jobs, and go on to the finished page.

On their computer: If a setting is off, offer that first (next paragraph). Otherwise offer an export (Claude: on a computer, Settings > Privacy > Export data. ChatGPT: Settings > Data controls > Export data), or let them tell you roughly how many jobs of each kind and in which months. Use exactly the numbers they say.

**A setting that is off.** When it is the only way to any history, ask in one line whether they want it on. Only on a yes, show them where, step by step, and let them press it. Never change a setting yourself. On a no, go on without it. Menus move, so look at the app's own help page first if you can. As of 30 December 2026: Claude (paid plans): Settings > Your Claude > **Search and reference chats**, on a phone Settings > Capabilities. ChatGPT: Settings > Personalization > Memory > **Reference chat history**. Gemini: Settings > Personal Intelligence > **Memory**, with Keep Activity on. The last two only recall some chats, so they can't give a count.

Then sort:

- Give every line one kind, and write the ones you keep to `data/sorted.tsv` (date, kind, title). `python3 titles.py --count data/sorted.tsv` then gives you every number: kinds, months, days, longest run, both ends of the year, and a set of pages for this person. Don't add them up in your head.
- Titles and dates are enough. Don't open a chat, and don't use what a tool shows you of its text, except the first line of a chat with no title or one called "New chat".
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

**Health, money, love, job hunting and moving country count, in broad words only.** Give each its kind like any other, and write the title in `data/sorted.tsv` as "health questions", "saving money", "about love", "a resume" or something as wide. Never a condition, medicine, symptom, test result or body part, never an amount, debt, salary or visa, never the name of a person or company, or whose it is. They are only counted: no `words`, `gacha`, `climb`, `habits`, `taste`, `ends`, `built` or `shift` text about them, and no joke. The one page that may name them is `life`, and never health. A course, study, project or app on one of these is ordinary work and keeps its title.

**Leave out completely:** self-harm, eating disorders, abuse, clients, and what is about other people. When in doubt, leave it out: nobody checks before the page is made. Do it without a word: never name these topics, say that you left something out, or count it, in the chat or on the page. People share their screens.

**Every number is counted from titles and dates, or told by the person.** Never estimate one to fill a page. If the titles don't support a page, skip it: two good pages are better than a guessed third. A title that says nothing goes to "could not sort", not to a guess.

## 2. Choose the pages

Always first `cover`; always last `tease`, `aura`, `summary`, in that order. In between go 5 to 7 of the 16 kinds below, fewer when the titles don't support them. **No two people should get the same recap.** `--count` ends with a set and an order made from this person's own list: start from that. Swap a page for one in reserve when the titles don't support it, or when another one says more about this person. Of `level`, `bill` and `race` take only one: they show the same numbers. Never fall back on the pages of the sample.

Then make each page theirs: write the `title` and the `intro` for what you found, not the sample's words again. A page with less than the smallest amount below is not shown.

| page | shows | good when |
|---|---|---|
| `level` | the count, split into kinds | it is bigger than they would guess |
| `bill` | the counts as a receipt, with a line of thanks | there are 3 kinds or more |
| `race` | the kinds run against each other. With `laps` they pass each other month by month | 3 kinds or more, best when the lead changed |
| `weather` | twelve months, one little figure falls for every job, a tap goes to a month | you read the whole year and some months were storms |
| `words` | 4 to 8 words that come back in the titles, each with how many titles | the words tell who they are |
| `gacha` | 2 to 5 odd or charming things they asked, in their own words, one for each turn of a machine | one of them makes you smile. Never something private or embarrassing |
| `climb` | the one thing they came back to most, 3 times or more | they never let go of it |
| `ends` | the first and the latest thing of the year | you read the whole year, and the two are far apart |
| `life` | 1 to 3 big things of life that they came through themselves, big wisp, small clouds. It goes last, right before `tease` | the chats plainly show them. Never guess one |
| `shift` | 2 to 4 dated phases | they moved from one thing to another |
| `built` | 4 or 6 things with a name that comes back in at least 2 titles. If you can't see that they are finished, call the page "สิ่งที่คุณลงมือทำ" (What you worked on), change its `intro` too, and write the months or the number of chats under each, never "done" | they forget how much is finished |
| `series` | 1 to 4 sets, 6 to 20 parts in all | they finished something long |
| `taste` | 2 or 3 likes and as many dislikes, from their own corrections or what you already know of them. Titles alone rarely tell: then skip it | they design or edit |
| `guess` | a question with 3 answers to tap, such as the busiest month. The biggest count is the right answer, no two alike | you read the whole year, and the answer isn't on an earlier page |
| `streak` | their own longest run of days in a row, 5 or more, with its first day | you read the whole year |
| `habits` | 2 or 3 things that come back in the titles, with how often or when as the line under each | the same work comes back in the titles |

- `intro` on a page adds a short teasing line before it. Use `\n` to break it.
- Put lively pages (`cover`, `level`, `tease`) between quiet ones.
- In `habits`, describe acts, never character. In every `intro`, tease, but claim nothing you didn't count.
- `life` is warm: the person comes first, the hard thing is small. Say that they came this far, never how a thing ended, never "remember when", no pity and no advice. Keep the sample's `title`, `note`, `line` and `intro`, or stay that close. It has no share button and is not in the film.
- In `shift`, the kind of a phase is the one whose share there is clearly above its share of the year, half as much again or more, with at least 5 chats. If fewer than two phases have one, leave the page out.

## 3. Write `data/me.json`

Start from the sample. This writes `data/me.json` and shows it to you without the class names:

```bash
python3 build.py --start th
```

(`en` for English.) Then change `lang`, `name`, `year`, `per`, `work` and `pages`: all of that is made up. `pages` holds one example of each of the 16 kinds, to show their fields: keep the 5 to 7 you chose, put them in your order and delete the others. Keep `types`, `words` and `credit` as they are, unless you write in another language; then translate `types` and `words`. Leave `music` and `make` empty.

- `work`: `type`, `count`, and `last` (YYYY-MM-DD, settles a tie). The biggest kind decides the card.
- `guess`: `options` with `name` and `count`, `hint`, and what it says after a `right` or a `wrong` tap. `streak`: `days`, `from` (YYYY-MM-DD), `line` with the dates, and `note` with the days of the whole year.
- `bill`: `total` (the word before the sum), `thanks`. `race`: `laps`, a line that `--count` prints; leave it out when the months are thin. `weather`: `months`, twelve counts, and `calls` if you want other words for clear, cloudy, rain and storm.
- `words`: `words` with `name` and `count`, `unit`, `note`. `climb`: `name`, `count`, `line` (what the number counts, in how many months). Pick the words yourself, then let the script count them: `python3 titles.py --count data/sorted.tsv WORD WORD`.
- `gacha`: `things` with `text` and `when`. `ends`: `first` and `last`, each with `when` and `text`, and `line` with the days between them. `--count` prints both ends.
- `life`: `things` with `topic`, `name` and `when` (a month, or empty). `topic` is one of `job`, `money`, `love`, `home` (moved home), `country` (moved country), `exam`, `tired` (from work), and `name` says just that and nothing more. `note`, `line`.
- `per`: one little figure stands for this many jobs. Aim for 40 to 80 figures, or 1 when there are fewer jobs.
- `types`: four texts for each of the ten kinds: class name, long label, short label, two lines for the card.
- `facts` on `summary`: three at most.
- `months` on `summary`: twelve counts. They add up to the same total as `work`. If you only have numbers they told you and no months, leave `months` and `monthsTitle` out.
- `things` on `built`: `type` is the kind that made it. `icon`: `doc` text, `calendar` plans and sheets, `layers` a site, app or set, `clap` film or story, `hand` something to tap or try, `brush` a picture or sign. For `habits`: `again` did it over, `lock` made a rule, `rest` stopped and came back.
- Longest that sits well, for one line, not counting Thai marks above and below: page title 16, phase line 20, thing name 16, thing text 22, habit name 18, habit line 21, taste 18, fact label 14, a word 12, a thing asked 44, an end 36, `climb` name 18.

## 4. Build and look

```bash
python3 build.py data/me.json out/index.html
```

Look at it yourself, at phone size (about 411 x 750), if you can open a browser. A tap on the right half or the right arrow key goes on, the pack opens with a slide along its dashed line or that key. Give each page 5 seconds, the count on `level` takes a while. Check on every page that no text is cut or covered, the card too. Then make the picture of the last page, so that you have it ready:

```bash
python3 shots.py out/index.html out/my-aura.png
```

It shows their card, so keep it to yourself for now. Don't send it, show it or say what is on it before they have opened the pack. If it says "no picture", go on without it.

Then hand the page over: on their computer the full path; in a chat app the file itself, or a private page in the app if it makes those, because a path is no use there. With it go two short lines at most:

> เปิดแล้วแตะไปทีละหน้า พอถึงซองให้เลื่อนนิ้วตามรอยประ
> เปิดซองแล้วอยากได้รูป พิมพ์ว่า "ขอรูป"

The second line only if you have the picture. When they ask for it, send `my-aura.png` as an image, not inside the text; some apps let a page save nothing. If you could read only part of the year, or couldn't look at the page yourself, say that in one more short line. Counts, months, exports and changes only when they ask.

Say nothing about the class, not even that you have seen it. Never upload or post the page for them.
