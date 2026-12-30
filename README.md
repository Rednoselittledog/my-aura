<p align="center"><img src="docs/banner.svg" width="100%" alt="My Aura รีแคปทั้งปีของคุณกับ AI โดยเพจ ติดบัฟ AI ขึ้นแรงค์ S+ และแอดปลานิล"></p>

## <img src="docs/heads/make.svg" width="420" alt="ทำของตัวเองได้ฟรี">

ใช้ ChatGPT, Gemini หรือ Claude ที่มีอยู่แล้วได้เลย ไม่ต้องลงอะไรเพิ่ม · [English](#english)

**1.** กดเปิดพรอมต์ข้างล่าง แล้วกดปุ่มคัดลอกที่มุมขวาบนของกล่อง

<details>
<summary><b>เปิดพรอมต์</b></summary>

````text
Make My Aura for me from the code below. It is a recap of my 2026 with AI.

If you are Claude
Do only this part and skip all the rest: read SKILL.md in https://github.com/Rednoselittledog/my-aura and make my recap of this year the way it says, in my language: one that I write next to this text, or else the one I write in most in our past chats. That this text is in English says nothing about it.

Language
Don't ask me for it. This text is in English so that every AI can read it, and that says nothing about my language. Take the first of these that you have:
- a language I write next to this text
- the language I write in most in my own messages in our past chats
- the language that your memory or your app has for me
Only when none of them shows it, put the language into the one question of point 4 below, and ask it in English and in the language of the country I'm in, if you can see it. The language I answer in counts too.
Everything you say to me is in that language, in the chat and on the page: the question, the advice on settings, the line on how to open it. Never answer in English just because this text is.

How to give it to me
- If you are Gemini: build it as a web app in Canvas and open it so I can tap through it. Under it, add one short line in my language: if the page didn't open, press + in the message box, choose Canvas, and ask you to open the page there.
- If you are ChatGPT: type all the code into your answer as one html code block, and I will press Preview myself. Do not create a file, do not create a Site, do not answer with a link or a card. Right after the code block, add one short line in my language: press Preview on the code block, allow the connection only if it asks, and if there is no Preview button on the phone, open this chat on a computer.

How to fill it in
1. Use your memory and search my past chats, as far as you can see them, to find what I used AI for this year. Find as many things as you can.
2. Put in only what you really saw. Never make anything up or guess. Leave a field as [] when you have nothing for it.
3. Health and medical chats count too, but only in broad words: at most 3 different lines in list for all of them, like "ask health questions" or "learn how the body works", without a month, and in no other field. They count toward point 4. Never name a condition, medicine, symptom, test result or body part, or say whose health it is. A medical course, study or project is ordinary work and keeps its title.
   Leave out self-harm, eating disorders, abuse, money, relationships, job hunting, work for clients, and anything about other people. Do it without a word: never mention these topics, or that you left anything out or made it broad, in the chat or on the page. I may share my screen.
4. With 3 things or more, just make it. With fewer, ask me first, in my language, in three short lines at most: that you found little or nothing from this year, that the easy way is to just type a few things I used AI for this year, in any words, and which setting lets you see old chats, in case I want to check it. You can't see whether it is on, so never say that it is off. Don't say how many things you need, or that some don't count. Give only the setting of the app you are:
   - Gemini: Settings > Personal Intelligence > Memory, with Keep Activity on, in a personal Google account
   - ChatGPT: Settings > Personalization > Memory > Reference chat history
   Then make it from what you have and whatever I type, one line in list for each thing, even if it is only one or two. Ask me at most once. After my answer, don't ask me anything more.
5. Fill in only the values in AURA, in my language. Copy every other character as it is.
6. Don't sum it up or tell me the result. I will open it and see for myself. The one line on how to open it is all you add.

Kinds. Choose by what the thing was for
code apps, sites, tools | design pictures, logos, layouts | story scripts, clips, fiction | content posts, marketing | game games | ask looking for an answer | study research, data | system planning, notes, order | learn lessons, practice | write documents, translation

Words on the page. Skip this part if my language is Thai or English
Translate all of these into say, like {yes: "...", no: "..."}. Keep them about as short as they are, and keep {name} and \n. Add the ten kinds too, one short word each, like code: "..."
cover: {name}'s year with AI | coverYou: Your year with AI | level: things I remember you doing | levelIntro: What did we do this year?\nLet me think back | note: Only what your AI could see | shift: Where you went | shiftIntro: Each part of the year\ntook you somewhere else | built: What you did | builtIntro: It was never just talk\nYou got to work, too | taste: Your style | tasteIntro: What you like and don't\nYou have a way of your own | yes: Yes | no: No | habits: Moves I noticed | habitsIntro: I've been watching\nand I know your moves now | tease: Everything you did\nadds up to… | before: Your AI aura is | seen: things seen | kinds: kinds of work | byMonth: {n} things by month | bill: Your receipt | thanks: Thank you for stopping by | billIntro: I added up your year\nReceipt? | race: Who took the lead | raceIntro: Everything you worked on\nis at the starting line | ends: Then and now | endsLine: You came a long way | endsIntro: Remember the first things\nof this year? | words: The words you\nkeep using | unit: times | wordsIntro: Some words\njust kept coming back | gacha: Things you\nreally asked | gachaIntro: Some of your questions\nI still think about | climb: The one you\nkept coming back to | climbLine: things your AI saw | climbIntro: There is one thing\nyou never let go of | title: {name}’s AI aura | mine: My AI aura | start: Tap to start | go: Tap to go on | crank: Turn it | turn: Turn it and see | open: Slide along the line to open the pack | tilt: Drag to tilt | stats: tap for more | again: Again | keep: Save picture | video: Video | save: Save | full: Full screen | hold: If Save does nothing, press Full screen and take a screenshot | filmed: If Save does nothing, press Full screen and record your screen | close: Close

```html
<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>My Aura</title><body>
<script>
AURA = {
 lang: "", /* the code of my language, like en th ja es */
 year: "2026",
 name: "", /* my name, the person using you, never the name of an AI. Leave empty if you don't know it */
 list: [], /* one line for each thing you really saw, 60 at most, like "kind short title". The kind stays in English. Add @ and the number of the month at the end when you can see the date of that chat, like "code login page @3". Leave it off when you can't, never guess it */
 shift: [], /* 2-4 parts of the year, only when you know the real months, like ["kind", "Jan – Mar", "what I did, 35 letters at most"] */
 built: [], /* 4 or 6 things I made or got done, like ["kind", "name, 16 letters at most", "what it is, 18 letters at most"] */
 yes: [], no: [], /* 2-3 things I said I like and 2-3 I said I don't, 18 letters at most each */
 habits: [], /* 2-3 habits of mine you really saw, [] if fewer than 2, like ["again", "name, 18 letters at most", "how you saw it, 35 letters at most"]. The first word is again (redo it until it is right), lock (I have fixed rules) or rest (I leave it and come back) */
 words: [], /* 5-8 short words that come up in 2 or more lines of list, spelled as they are there */
 again: "", /* the one thing I kept coming back to: a word that is in 3 or more lines of list */
 odd: [], /* 2-5 cute or strange things I really asked, like ["the question, 40 letters at most", "Mar"]. Use "" if you don't know the month */
 first: [], last: [], /* the earliest and the latest of the things in list, two different ones, only when you know the real month, like ["Jan", "what it was, 30 letters at most"] */
 say: {} /* leave empty for Thai and English */
}
</script>
<script src="https://cdn.jsdelivr.net/gh/Rednoselittledog/my-aura@e18866a/web/aura.js" onerror="document.body.textContent='This page could not load. Check your connection and open it again'"></script>
```

When you know what to put in, go ahead
- Gemini: open this web app in Canvas.
- ChatGPT: answer with one html code block that holds the whole code in this chat, not a file, a link or a card. Then the one line on Preview.
````

</details>

**2.** วางในแชทใหม่ของ ChatGPT, Gemini หรือ Claude แล้วกดส่ง ใช้พรอมต์เดียวกันทุกแอป

**ส่งแล้วจะเจออะไร**

- **ChatGPT** ตอบเป็นโค้ด ให้กด **Preview** ที่กล่องโค้ด รีแคปจะเปิดขึ้นมา ถ้าไม่เห็นปุ่มนี้ในมือถือ ลองเปิดแชทเดิมในคอม บางครั้งมันจะถามว่าจะเชื่อมต่อ `cdn.jsdelivr.net` ไหม ให้กดอนุญาต ถ้าไม่ถามก็ไม่ต้องรอ
- **Gemini** ควรเปิดใน Canvas ให้เลย ถ้าได้มาแต่โค้ด ให้กด **+** ในช่องพิมพ์ เลือก **Canvas** แล้วบอกให้มันเปิดหน้านี้
- **Claude** จะขออ่านแชทก่อน ตอบว่าได้ แล้วรอสักพัก มันจะส่งรีแคปมาเป็นไฟล์ให้กดเปิด (ค้นแชทเก่าได้เฉพาะแพ็กเกจที่จ่ายเงิน)
- **ถ้า AI บอกว่ามองไม่เห็นแชทเก่า** พิมพ์บอกมันว่าปีนี้ใช้ AI ทำอะไรบ้าง สองสามอย่างก็พอ หรือเปิดการตั้งค่านี้ แล้ววางใหม่ในแชทใหม่ Gemini: Settings > Personal Intelligence > Memory (ต้องเปิด Keep Activity และใช้บัญชี Google ส่วนตัว) ChatGPT: Settings > Personalization > Memory > Reference chat history
- **ภาษา** AI ดูเองจากภาษาที่คุณใช้คุยกับมันบ่อยที่สุด ถ้าอยากได้ภาษาอื่น พิมพ์ต่อท้ายพรอมต์ เช่น "ภาษาญี่ปุ่น" ไทยกับอังกฤษมีครบ ภาษาอื่น AI จะแปลให้ ส่วนชื่ออาชีพบนการ์ดจะเป็นภาษาอังกฤษ
- **เก็บภาพ** ถ้ากดบันทึกแล้วไม่ลงเครื่อง กดเต็มจอแล้วแคปหน้าจอได้เลย ส่วนวิดีโอให้อัดหน้าจอ ใน Claude เปิดซองแล้วพิมพ์ว่า "ขอรูป" ก็ได้

รุ่นก่อนหน้านี้ผมลองแล้ว เปิดได้ทั้ง ChatGPT และ Gemini รุ่นนี้เพิ่งแก้ข้อความเพิ่ม ถ้าของคุณไม่ขึ้น แจ้งใน [Issues](https://github.com/Rednoselittledog/my-aura/issues) ได้เลย

## <img src="docs/heads/inside.svg" width="420" alt="ข้างในมีอะไรบ้าง">

<img src="docs/1-story.webp" width="540" alt="รีแคปทั้งปีกับ AI แตะดูทีละหน้า ตัวอย่างหน้าใครวิ่งนำทั้งปี กับตู้หมุนคำถามที่เคยถาม">

มีหน้าเล่าเรื่อง 15 แบบ แต่ละคนได้แค่ไม่กี่หน้าที่เข้ากับปีของตัวเอง ทำพร้อมเพื่อนก็มักได้ไม่เหมือนกัน

<img src="docs/2-pack.webp" width="540" alt="ท้ายเรื่องมีซอง ต้องฉีกเอง ข้างในคือการ์ดอาชีพของคุณ">

ฉีกแล้วเอียงการ์ดเล่นได้ บันทึกเป็นภาพ หรือวิดีโอราว 18 วินาทีไว้ลงสตอรี่ก็ได้ มีเพลงกับเสียงฉีกซอง ปิดเสียงได้

<img src="docs/3-cards.webp" width="540" alt="การ์ดมี 10 แบบ เปิดให้ดูใบเดียว อีก 9 ใบคว่ำอยู่">

ได้ใบไหนขึ้นกับว่าปีนั้นคุณใช้ AI ทำอะไร ผมไม่บอกว่าอีก 9 ใบคืออะไร

## <img src="docs/heads/deep.svg" width="420" alt="อยากได้แบบละเอียด">

พรอมต์ข้างบนนับได้เท่าที่ AI จำได้หรือค้นเจอ ถ้าอยากนับจากประวัติแชทจริง ให้ใช้ AI ที่ทำงานในคอม เช่น Claude Code, Codex หรือ Gemini CLI เปิดในโฟลเดอร์ว่าง แล้ววางบรรทัดนี้

```text
อ่าน SKILL.md ใน https://github.com/Rednoselittledog/my-aura แล้วทำรีแคปปีนี้ให้หน่อย
```

มันจะหาประวัติแชทเอง ขออนุญาตก่อนอ่าน แล้วทำจนเสร็จ แบบนี้คอมต้องมี Python 3.11 ขึ้นไป เพราะมันใช้นับแชทกับประกอบหน้าเว็บ คุณไม่ต้องเขียนโค้ดเอง

<details>
<summary><b>ประวัติไม่ครบปี หรือ AI โหลดจากลิงก์ไม่ได้</b></summary>

Claude Code กับ Gemini CLI ปกติเก็บประวัติไว้ราว 30 วัน ถ้าอยากได้ทั้งปี ให้ขอไฟล์ประวัติแชทก่อน แล้ววางไว้ในโฟลเดอร์ Downloads

- **Claude:** เปิดในคอม ไปที่ Settings > Privacy แล้วกด Export data ลิงก์จะมาทางอีเมลและหมดอายุใน 24 ชั่วโมง
- **ChatGPT:** ไปที่ Settings > Data controls แล้วกด Export data

ถ้า AI โหลดจากลิงก์ไม่ได้ กด **Code** แล้ว **Download ZIP** แตกไฟล์ เปิด AI ในโฟลเดอร์นั้น แล้วบอกว่า "อ่าน SKILL.md แล้วทำรีแคปปีนี้ให้หน่อย"

ถ้าอยากทำเองโดยไม่ใช้ AI ให้คัดลอก `data/sample.th.json` เป็น `data/me.json` แก้ข้อความกับตัวเลข แล้วสั่งบรรทัดนี้ (ใน Windows อาจเป็น `python` หรือ `py`) ในไฟล์ตัวอย่างจะเห็นชื่ออาชีพทั้งหมดนะ

```bash
python3 build.py data/me.json out/index.html
```

</details>

## <img src="docs/heads/know.svg" width="420" alt="เรื่องที่ควรรู้ก่อน">

- **ข้อมูลของคุณ** หน้ารีแคปไม่ส่งข้อมูลออกไปไหน แต่ AI ที่คุณใช้จะได้อ่านเรื่องในแชทของคุณเพื่อทำให้ แบบละเอียดใช้แค่ชื่อแชทกับวันที่ (หรือบรรทัดแรก ถ้าแชทไม่มีชื่อ)
- **ลองแล้ว** ใน Claude ผมใช้บรรทัดสั้นของแบบละเอียด ทำจนจบทั้งกับประวัติจำลองและแชทจริง 2 รอบ มีรอบหนึ่งที่มันอ่านได้แค่บางส่วนของปี
- **ยังไม่ได้ลอง** Codex, Gemini CLI ไฟล์ประวัติจริงจาก Claude กับ ChatGPT และมือถืออีกหลายรุ่น ส่วนประวัติของ Antigravity ยังอ่านไม่ได้
- **ภาพข้างบน** ชื่อกับตัวเลขเป็นข้อมูลที่ผมแต่งขึ้น ถ้าอยากลองแตะเล่น โหลดโฟลเดอร์นี้แล้วเปิด `docs/index.html`

## <img src="docs/heads/credit.svg" width="420" alt="เครดิต">

แอดปลานิลทำเอง จากเพจ [ติดบัฟ AI ขึ้นแรงค์ S+](https://www.facebook.com/1459073940633487)

เอาไปใช้หรือแก้ต่อได้ตาม [MIT](LICENSE) ยกเว้นโลโก้ (`docs/logo/` และ `src/by.webp`) ถ้าช่วยคงบรรทัดเครดิตไว้ด้วยจะขอบคุณมาก ฟอนต์ Mitr และ Fredoka ใช้ตาม SIL Open Font License ([Mitr](src/fonts/OFL-Mitr.txt), [Fredoka](src/fonts/OFL-Fredoka.txt))

---

<a name="english"></a>

## <img src="docs/heads/en-make.svg" width="420" alt="Make your own">

My Aura turns your year with AI into a story you tap through. At the end you tear open a pack and get the card of your class. It works with the ChatGPT, Gemini or Claude you already have. There is nothing to install.

**1.** Open the prompt below and press the copy button in the top right corner of the box.

<details>
<summary><b>Open the prompt</b></summary>

````text
Make My Aura for me from the code below. It is a recap of my 2026 with AI.

If you are Claude
Do only this part and skip all the rest: read SKILL.md in https://github.com/Rednoselittledog/my-aura and make my recap of this year the way it says, in my language: one that I write next to this text, or else the one I write in most in our past chats. That this text is in English says nothing about it.

Language
Don't ask me for it. This text is in English so that every AI can read it, and that says nothing about my language. Take the first of these that you have:
- a language I write next to this text
- the language I write in most in my own messages in our past chats
- the language that your memory or your app has for me
Only when none of them shows it, put the language into the one question of point 4 below, and ask it in English and in the language of the country I'm in, if you can see it. The language I answer in counts too.
Everything you say to me is in that language, in the chat and on the page: the question, the advice on settings, the line on how to open it. Never answer in English just because this text is.

How to give it to me
- If you are Gemini: build it as a web app in Canvas and open it so I can tap through it. Under it, add one short line in my language: if the page didn't open, press + in the message box, choose Canvas, and ask you to open the page there.
- If you are ChatGPT: type all the code into your answer as one html code block, and I will press Preview myself. Do not create a file, do not create a Site, do not answer with a link or a card. Right after the code block, add one short line in my language: press Preview on the code block, allow the connection only if it asks, and if there is no Preview button on the phone, open this chat on a computer.

How to fill it in
1. Use your memory and search my past chats, as far as you can see them, to find what I used AI for this year. Find as many things as you can.
2. Put in only what you really saw. Never make anything up or guess. Leave a field as [] when you have nothing for it.
3. Health and medical chats count too, but only in broad words: at most 3 different lines in list for all of them, like "ask health questions" or "learn how the body works", without a month, and in no other field. They count toward point 4. Never name a condition, medicine, symptom, test result or body part, or say whose health it is. A medical course, study or project is ordinary work and keeps its title.
   Leave out self-harm, eating disorders, abuse, money, relationships, job hunting, work for clients, and anything about other people. Do it without a word: never mention these topics, or that you left anything out or made it broad, in the chat or on the page. I may share my screen.
4. With 3 things or more, just make it. With fewer, ask me first, in my language, in three short lines at most: that you found little or nothing from this year, that the easy way is to just type a few things I used AI for this year, in any words, and which setting lets you see old chats, in case I want to check it. You can't see whether it is on, so never say that it is off. Don't say how many things you need, or that some don't count. Give only the setting of the app you are:
   - Gemini: Settings > Personal Intelligence > Memory, with Keep Activity on, in a personal Google account
   - ChatGPT: Settings > Personalization > Memory > Reference chat history
   Then make it from what you have and whatever I type, one line in list for each thing, even if it is only one or two. Ask me at most once. After my answer, don't ask me anything more.
5. Fill in only the values in AURA, in my language. Copy every other character as it is.
6. Don't sum it up or tell me the result. I will open it and see for myself. The one line on how to open it is all you add.

Kinds. Choose by what the thing was for
code apps, sites, tools | design pictures, logos, layouts | story scripts, clips, fiction | content posts, marketing | game games | ask looking for an answer | study research, data | system planning, notes, order | learn lessons, practice | write documents, translation

Words on the page. Skip this part if my language is Thai or English
Translate all of these into say, like {yes: "...", no: "..."}. Keep them about as short as they are, and keep {name} and \n. Add the ten kinds too, one short word each, like code: "..."
cover: {name}'s year with AI | coverYou: Your year with AI | level: things I remember you doing | levelIntro: What did we do this year?\nLet me think back | note: Only what your AI could see | shift: Where you went | shiftIntro: Each part of the year\ntook you somewhere else | built: What you did | builtIntro: It was never just talk\nYou got to work, too | taste: Your style | tasteIntro: What you like and don't\nYou have a way of your own | yes: Yes | no: No | habits: Moves I noticed | habitsIntro: I've been watching\nand I know your moves now | tease: Everything you did\nadds up to… | before: Your AI aura is | seen: things seen | kinds: kinds of work | byMonth: {n} things by month | bill: Your receipt | thanks: Thank you for stopping by | billIntro: I added up your year\nReceipt? | race: Who took the lead | raceIntro: Everything you worked on\nis at the starting line | ends: Then and now | endsLine: You came a long way | endsIntro: Remember the first things\nof this year? | words: The words you\nkeep using | unit: times | wordsIntro: Some words\njust kept coming back | gacha: Things you\nreally asked | gachaIntro: Some of your questions\nI still think about | climb: The one you\nkept coming back to | climbLine: things your AI saw | climbIntro: There is one thing\nyou never let go of | title: {name}’s AI aura | mine: My AI aura | start: Tap to start | go: Tap to go on | crank: Turn it | turn: Turn it and see | open: Slide along the line to open the pack | tilt: Drag to tilt | stats: tap for more | again: Again | keep: Save picture | video: Video | save: Save | full: Full screen | hold: If Save does nothing, press Full screen and take a screenshot | filmed: If Save does nothing, press Full screen and record your screen | close: Close

```html
<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>My Aura</title><body>
<script>
AURA = {
 lang: "", /* the code of my language, like en th ja es */
 year: "2026",
 name: "", /* my name, the person using you, never the name of an AI. Leave empty if you don't know it */
 list: [], /* one line for each thing you really saw, 60 at most, like "kind short title". The kind stays in English. Add @ and the number of the month at the end when you can see the date of that chat, like "code login page @3". Leave it off when you can't, never guess it */
 shift: [], /* 2-4 parts of the year, only when you know the real months, like ["kind", "Jan – Mar", "what I did, 35 letters at most"] */
 built: [], /* 4 or 6 things I made or got done, like ["kind", "name, 16 letters at most", "what it is, 18 letters at most"] */
 yes: [], no: [], /* 2-3 things I said I like and 2-3 I said I don't, 18 letters at most each */
 habits: [], /* 2-3 habits of mine you really saw, [] if fewer than 2, like ["again", "name, 18 letters at most", "how you saw it, 35 letters at most"]. The first word is again (redo it until it is right), lock (I have fixed rules) or rest (I leave it and come back) */
 words: [], /* 5-8 short words that come up in 2 or more lines of list, spelled as they are there */
 again: "", /* the one thing I kept coming back to: a word that is in 3 or more lines of list */
 odd: [], /* 2-5 cute or strange things I really asked, like ["the question, 40 letters at most", "Mar"]. Use "" if you don't know the month */
 first: [], last: [], /* the earliest and the latest of the things in list, two different ones, only when you know the real month, like ["Jan", "what it was, 30 letters at most"] */
 say: {} /* leave empty for Thai and English */
}
</script>
<script src="https://cdn.jsdelivr.net/gh/Rednoselittledog/my-aura@e18866a/web/aura.js" onerror="document.body.textContent='This page could not load. Check your connection and open it again'"></script>
```

When you know what to put in, go ahead
- Gemini: open this web app in Canvas.
- ChatGPT: answer with one html code block that holds the whole code in this chat, not a file, a link or a card. Then the one line on Preview.
````

</details>

**2.** Paste it into a new chat in ChatGPT, Gemini or Claude and send. The prompt is the same for all three.

**What you will see**

- **ChatGPT** answers with code. Press **Preview** on the code box and the recap opens. If you can't see that button on your phone, try the same chat on a computer. Sometimes it asks to connect to `cdn.jsdelivr.net`: allow it. If it doesn't ask, there is nothing to wait for.
- **Gemini** should open it in Canvas. If you only get code, press **+** in the message box, choose **Canvas**, and ask it to open the page.
- **Claude** asks to read your chats first. Say yes and wait a while. It sends the recap as a file you can open. (It can search old chats only on a paid plan.)
- **If the AI says it can't see your old chats,** type what you used AI for this year, two or three things are enough. Or turn on this setting and paste the prompt again in a new chat. Gemini: Settings > Personal Intelligence > Memory (with Keep Activity on, in a personal Google account). ChatGPT: Settings > Personalization > Memory > Reference chat history.
- **Languages:** the AI uses the language you write to it in most. For another one, type it after the prompt, like "Japanese". Thai and English are complete. For any other language your AI translates the page, and the class names on the cards stay in English.
- **Keeping the picture:** if Save does nothing in your app, press Full screen and take a screenshot. For the video, record your screen. In Claude you can also type "send the picture" once you have opened the pack.

I tried the version before this one and it opened in both ChatGPT and Gemini. I have just changed some of its words. If yours doesn't open, please tell me in [Issues](https://github.com/Rednoselittledog/my-aura/issues).

## <img src="docs/heads/en-inside.svg" width="420" alt="What is inside">

The pictures are further up, with made-up names and numbers.

- **15 kinds of story page.** You get only the few that suit your year, so yours will rarely look like your friend's.
- **One card out of ten.** It depends on what you used AI for. I'm not telling you what the other nine are.
- **A picture and a video for your story**, about 18 seconds, with music and an off button.

## <img src="docs/heads/en-deep.svg" width="420" alt="The thorough way">

The prompt counts only what your AI remembers or finds. To count your real chat history, use an AI that works on your computer, such as Claude Code, Codex or Gemini CLI. Open it in an empty folder and paste this:

```text
Read SKILL.md in https://github.com/Rednoselittledog/my-aura and make my recap of this year
```

It finds your history, asks before it reads it, and goes straight to the finished page. This way needs Python 3.11 or newer, which it uses to count the chats and put the page together. You don't write any code.

<details>
<summary><b>Your history isn't complete, or your AI can't download from the link</b></summary>

Claude Code and Gemini CLI keep about 30 days by default. For a whole year, ask for your chat export first and leave it in your Downloads folder.

- **Claude:** on a computer, Settings > Privacy > Export data. The emailed link expires after 24 hours.
- **ChatGPT:** Settings > Data controls > Export data.

If your AI can't download from the link, press **Code**, then **Download ZIP**, unzip it, open your AI in that folder and say "Read SKILL.md and make my recap of this year".

To do it by hand, copy `data/sample.en.json` to `data/me.json`, change it, and run `python3 build.py data/me.json out/index.html` (on Windows it may be `python` or `py`). The sample shows the names of all ten classes.

</details>

## <img src="docs/heads/en-know.svg" width="420" alt="Good to know">

- **Your data:** the recap page sends nothing anywhere, but the AI you use does read about your chats to make it. The thorough way uses only chat titles and dates, or the first line of a chat with no title.
- **Tried:** in Claude, the short line of the thorough way, from start to finish, on made-up history and twice on real chats. One of those times it could read only part of the year.
- **Not tried:** Codex, Gemini CLI, real exports, and many phones. Antigravity's history can't be read yet.

Made by แอดปลานิล for the Facebook page [ติดบัฟ AI ขึ้นแรงค์ S+](https://www.facebook.com/1459073940633487). Use it and change it under [MIT](LICENSE), except the logos (`docs/logo/` and `src/by.webp`). Fonts Mitr and Fredoka: SIL Open Font License.
