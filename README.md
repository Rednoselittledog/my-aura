<p align="center"><img src="docs/banner.svg" width="100%" alt="My Aura รีแคปทั้งปีของคุณกับ AI โดยเพจ ติดบัฟ AI ขึ้นแรงค์ S+ และแอดปลานิล"></p>

<p align="center">
  <img src="docs/tags/classes.svg" alt="10 secret classes">
  <img src="docs/tags/language.svg" alt="Thai and English">
  <img src="docs/tags/tested.svg" alt="tested with Claude Code">
  <img src="docs/tags/python.svg" alt="Python 3.11 or newer">
  <a href="LICENSE"><img src="docs/tags/license.svg" alt="MIT license"></a>
</p>

# My Aura

รีแคปทั้งปีของคุณกับ AI แบบแตะไปทีละหน้า จบด้วยการฉีกซองได้การ์ดอาชีพของตัวเอง

[English below](#english)

![หน้าตัวอย่างของ My Aura](docs/pages.webp)

ข้อมูลในภาพเป็นข้อมูลที่ผมแต่งขึ้น และเปิดการ์ดให้ดูใบเดียว ถ้าอยากลองแตะดู ให้โหลดโฟลเดอร์นี้แล้วเปิดไฟล์ `docs/index.html`

## ได้อะไรบ้าง

- **หน้าเว็บไฟล์เดียว** เปิดบนมือถือหรือคอมได้เลย ตัวหน้าเว็บไม่ส่งข้อมูลออกไปไหน
- **หน้าเล่าเรื่อง 15 แบบ** แต่ละคนได้ 5 ถึง 7 หน้าที่เข้ากับปีของตัวเอง เช่น งานไหนวิ่งนำ พยากรณ์งานทั้งปี หรือตู้หมุนที่สุ่มคำถามเก่า ๆ ของคุณขึ้นมา
- **การ์ดอาชีพ 1 ใบจาก 10 แบบ** ขึ้นกับว่าปีนั้นคุณใช้ AI ทำอะไร ได้ใบไหนต้องฉีกซองดูเอง เอียงการ์ดเล่นได้
- **ภาพกับวิดีโอไว้ลงสตอรี่** ภาพขนาด 1080x1920 และวิดีโอราว 18 วินาที
- **เพลงและเสียงฉีกซอง** มีปุ่มปิดเสียง

![การ์ดที่เปิดให้ดู 1 ใบ อีก 9 ใบคว่ำอยู่](docs/ten.webp)

## วิธีทำของตัวเอง

เปิด AI ในโฟลเดอร์ว่าง แล้ววางข้อความนี้

```text
อ่าน SKILL.md ใน https://github.com/Rednoselittledog/my-aura แล้วทำรีแคปปีนี้ให้หน่อย
```

ต้องเป็น AI ที่อ่านไฟล์และรัน Python ในเครื่องได้ เช่น Claude Code, Codex, Gemini CLI หรือ Antigravity และเครื่องต้องมี Python 3.11 ขึ้นไป ไม่ต้องลงอะไรเพิ่ม

**AI จะหาประวัติแชทให้เอง** โดยดูแค่ว่ามีที่ไหนบ้าง แล้วถามคุณก่อนเปิดอ่านทุกครั้ง

- เครื่องมือค้นแชทเก่าของแอปที่คุณใช้ ถ้ามี
- ประวัติของ Claude Code, Codex และ Gemini CLI ในเครื่อง
- ไฟล์ประวัติแชทของ Claude หรือ ChatGPT ที่โหลดไว้ในโฟลเดอร์ Downloads

มันถามแค่ว่าขออ่านได้ไหม ที่เหลือมันดูจากชื่อแชทเอง แล้วทำจนเสร็จเลย ส่วนได้อาชีพอะไร ต้องฉีกซองดูเอง

### ถ้าประวัติไม่ครบปี

Claude Code กับ Gemini CLI ปกติเก็บไว้แค่ราว 30 วัน ถ้าอยากได้ทั้งปี ให้ขอไฟล์ประวัติแชทก่อน

- **Claude:** เปิดในคอม ไปที่ Settings > Privacy แล้วกด Export data ลิงก์จะมาทางอีเมลและหมดอายุใน 24 ชั่วโมง
- **ChatGPT:** ไปที่ Settings > Data controls แล้วกด Export data

ถ้าไม่มีเลย ก็บอกตัวเลขกับเรื่องของปีนี้ให้ AI ฟังแทนได้

### ถ้า AI โหลดจากลิงก์ไม่ได้

กด **Code** แล้ว **Download ZIP** แตกไฟล์ เปิด AI ในโฟลเดอร์นั้น แล้วบอกว่า "อ่าน SKILL.md แล้วทำรีแคปปีนี้ให้หน่อย"

ถ้าอยากทำเองโดยไม่ใช้ AI ให้คัดลอก `data/sample.th.json` เป็น `data/me.json` แล้วแก้ข้อความกับตัวเลข ในไฟล์นี้จะเห็นชื่ออาชีพทั้งหมด จากนั้นสั่ง (ใน Windows คำสั่งอาจเป็น `python` หรือ `py`)

```bash
python3 build.py data/me.json out/index.html
```

## เรื่องที่ควรรู้ก่อน

- **ข้อมูลของคุณ:** `titles.py` ดึงแค่ชื่อแชทกับวันที่ (หรือบรรทัดแรก ถ้าแชทไม่มีชื่อ) และทำงานในเครื่อง แต่ AI ที่คุณใช้จะได้อ่านรายชื่อนั้นเพื่อแบ่งประเภท ไฟล์ใน `data/` ถูกกันไม่ให้ขึ้น GitHub ไว้แล้ว
- **ที่ลองแล้ว:** ทำตั้งแต่ต้นจนจบด้วย Claude จากประวัติจำลอง กับรายชื่อแชทจริงใน Claude 1 รอบ และเปิดในเบราว์เซอร์ขนาดจอมือถือ รอบแชทจริงตัวค้นแชทให้อ่านได้แค่บางส่วนของปี ถ้าคุยเยอะและอยากได้ครบปี ใช้ไฟล์ประวัติแชทดีกว่า
- **ที่ยังไม่ได้ลอง:** AI ตัวอื่น มือถือทุกรุ่น และไฟล์ประวัติจริงของ Claude, ChatGPT, Codex กับ Gemini CLI ผมทดสอบด้วยไฟล์จำลองที่มีรูปแบบเดียวกัน ส่วนประวัติของ Antigravity ยังอ่านไม่ได้ ถ้าไฟล์ของคุณอ่านไม่ได้ แจ้งใน Issues ได้เลย
- **ภาษา:** มีตัวอย่างไทยกับอังกฤษ ภาษาอื่นให้ AI แปลได้ แต่ผมยังไม่ได้ลอง

## เครดิต

**เพจ Facebook** [ติดบัฟ AI ขึ้นแรงค์ S+](https://www.facebook.com/1459073940633487) · ทำโดย แอดปลานิล

เอาไปใช้หรือแก้ต่อได้ตาม [MIT](LICENSE) ยกเว้นโลโก้ (`docs/logo/` และ `src/by.webp`) ถ้าช่วยคงบรรทัดเครดิตไว้ด้วยจะขอบคุณมาก ฟอนต์ Mitr และ Fredoka ใช้ตาม SIL Open Font License ([Mitr](src/fonts/OFL-Mitr.txt), [Fredoka](src/fonts/OFL-Fredoka.txt))

---

## English

**My Aura** turns a year of work with your AI into a story you tap through. At the end you tear open a pack and get the card of your class. The pictures above show made-up data and only one card; to try it, download this folder and open `docs/en.html`.

- **One page in one file.** It opens on a phone or a computer, and the page itself sends nothing anywhere.
- **15 kinds of story page.** You get the 5 to 7 that suit your year: which kind of work took the lead, the weather of your year, or a machine that hands back questions you once asked.
- **One card out of ten.** It depends on what you used AI for that year. Which one is yours stays secret until you tear the pack. You can tilt it.
- **A picture and a video for your story**, 1080x1920 and about 18 seconds.
- **Music and the sound of tearing**, with an off button.

### Make your own

Open your AI in an empty folder and paste this:

```text
Read SKILL.md in https://github.com/Rednoselittledog/my-aura and make my recap of this year
```

It has to be an AI that can read files and run Python on your computer, such as Claude Code, Codex, Gemini CLI or Antigravity. You need Python 3.11 or newer and nothing else.

**It finds your chat history by itself.** It only looks at which places exist, and asks you before it opens any of them:

- the past-chat search of the app you use, if it has one
- the history that Claude Code, Codex and Gemini CLI keep on your computer
- an export of Claude or ChatGPT in your Downloads folder

The only question is whether it may read them. It works out the rest from the titles and goes straight to the finished page. Which class you got is for you to find out when you tear the pack.

**If the year isn't complete:** Claude Code and Gemini CLI keep only about 30 days by default. For a whole year, ask for your chat export first. Claude: on a computer, Settings > Privacy > Export data (the emailed link expires after 24 hours). ChatGPT: Settings > Data controls > Export data. With no history at all, you can tell your AI the numbers and stories yourself.

**If your AI can't download from the link:** press **Code**, then **Download ZIP**, unzip it, open your AI in that folder and say "Read SKILL.md and make my recap of this year".

To do it by hand, copy `data/sample.en.json` to `data/me.json` (it shows the names of all ten classes), change it, and run `python3 build.py data/me.json out/index.html` (on Windows the command may be `python` or `py`).

### Good to know

- **Your data:** `titles.py` takes only chat titles and dates (or the first line, for a chat with no title), on your computer. The AI you use then reads that list to sort it. Your files in `data/` are kept out of git.
- **Tried:** from start to finish with Claude on made-up history and once on real chat titles, and in phone-sized browser windows. In the real run Claude's chat search gave only part of the year; if you chat a lot, an export is the way to a whole year.
- **Not tried:** other AIs, every phone, languages other than Thai and English, and real history from an export, Codex or Gemini CLI. I tested with made-up files of the same shape. Antigravity's history can't be read yet. If yours can't be read, please open an issue.

### Credit

**Facebook page** [ติดบัฟ AI ขึ้นแรงค์ S+](https://www.facebook.com/1459073940633487) · made by แอดปลานิล

Use it and change it under [MIT](LICENSE), except the logos (`docs/logo/` and `src/by.webp`). Please keep the credit line if you can. Fonts Mitr and Fredoka: SIL Open Font License.
