<p align="center">
  <img src="docs/logo/page.svg" width="64" alt="โลโก้เพจ ติดบัฟ AI ขึ้นแรงค์ S+">
  &nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo/maker-dark.svg">
    <img src="docs/logo/maker-light.svg" width="64" alt="โลโก้แอดปลานิล">
  </picture>
</p>

<h1 align="center">My Aura</h1>

<p align="center">รีแคปทั้งปีของคุณกับ AI แบบแตะไปทีละหน้า จบด้วยการฉีกซองได้การ์ดอาชีพของตัวเอง<br><br><a href="#english">English below</a></p>

![หน้าตัวอย่างของ My Aura](docs/pages.webp)

ข้อมูลในภาพเป็นข้อมูลที่ผมแต่งขึ้น และเปิดการ์ดให้ดูใบเดียว ถ้าอยากลองแตะดู ให้โหลดโฟลเดอร์นี้แล้วเปิดไฟล์ `docs/index.html`

## ได้อะไรบ้าง

- **หน้าเว็บไฟล์เดียว** เปิดบนมือถือหรือคอมได้เลย ตัวหน้าเว็บไม่ส่งข้อมูลออกไปไหน
- **การ์ดอาชีพ 1 ใบจาก 10 แบบ** ขึ้นกับว่าปีนั้นคุณใช้ AI ทำอะไร ได้ใบไหนต้องฉีกซองดูเอง เอียงการ์ดเล่นได้
- **ภาพกับวิดีโอไว้ลงสตอรี่** ภาพขนาด 1080x1920 และวิดีโอราว 18 วินาที
- **เพลงและเสียงฉีกซอง** มีปุ่มปิดเสียง

![การ์ดที่เปิดให้ดู 1 ใบ อีก 9 ใบคว่ำอยู่](docs/ten.webp)

## วิธีทำของตัวเอง

ต้องมี AI ที่อ่านไฟล์ในเครื่องได้ ผมใช้ Claude Code และต้องมี Python 3.11 ขึ้นไปในเครื่อง ไม่ต้องลงอะไรเพิ่ม

**1. โหลดโฟลเดอร์นี้** กด **Code** แล้ว **Download ZIP** จากนั้นแตกไฟล์

**2. เตรียมประวัติแชททั้งปี** เลือกเฉพาะที่คุณใช้

- **Claude:** เปิดในคอม ไปที่ Settings > Privacy แล้วกด Export data ลิงก์จะมาทางอีเมลและหมดอายุใน 24 ชั่วโมง
- **ChatGPT:** ไปที่ Settings > Data controls แล้วกด Export data
- **Claude Code:** ไม่ต้องโหลดอะไร แต่ปกติมันเก็บประวัติในเครื่องไว้แค่ 30 วัน

**3. เปิด AI ในโฟลเดอร์นี้** ถ้าใช้ Claude Code ให้เปิด Terminal ในโฟลเดอร์ที่แตกไฟล์ไว้ แล้วพิมพ์ `claude` จากนั้นบอกมันว่า

```text
อ่าน SKILL.md แล้วทำรีแคปปี 2026 ของฉัน ไฟล์ประวัติแชทอยู่ที่ <ที่อยู่ไฟล์ zip>
```

**4. ตรวจก่อนแชร์** AI จะถามชื่อกับเรื่องของปีนี้ก่อน แล้วให้ดูจำนวนงานกับข้อความที่เขียน แก้จนถูกแล้วเปิด `out/index.html`

ถ้าไม่มีไฟล์ประวัติ ก็บอกตัวเลขกับเรื่องของปีนี้ให้ AI ฟังแทนได้ หรือคัดลอก `data/sample.th.json` เป็น `data/me.json` แก้เอง (ในไฟล์นี้จะเห็นชื่ออาชีพทั้งหมด ถ้าอยากลุ้นให้ AI ทำให้) แล้วสั่ง (ใน Windows คำสั่งอาจเป็น `python` หรือ `py`)

```bash
python3 build.py data/me.json out/index.html
```

## เรื่องที่ควรรู้ก่อน

- **ข้อมูลของคุณ:** `titles.py` ดึงแค่ชื่อแชทกับวันที่ และทำงานในเครื่อง แต่ AI ที่คุณใช้จะได้อ่านรายชื่อนั้นเพื่อแบ่งประเภท ไฟล์ใน `data/` ถูกกันไม่ให้ขึ้น GitHub ไว้แล้ว
- **ที่ลองแล้ว:** ทำตั้งแต่ต้นจนจบด้วย Claude Code และเปิดในเบราว์เซอร์ขนาดจอมือถือ
- **ที่ยังไม่ได้ลอง:** AI ตัวอื่น มือถือทุกรุ่น และไฟล์ประวัติที่โหลดมาจริงจาก Claude กับ ChatGPT ผมทดสอบด้วยไฟล์จำลองที่มีรูปแบบเดียวกัน ถ้าไฟล์ของคุณอ่านไม่ได้ แจ้งใน Issues ได้เลย
- **ภาษา:** มีตัวอย่างไทยกับอังกฤษ ภาษาอื่นให้ AI แปลได้ แต่ผมยังไม่ได้ลอง

## เครดิต

**เพจ Facebook** [ติดบัฟ AI ขึ้นแรงค์ S+](https://www.facebook.com/1459073940633487) · ทำโดย แอดปลานิล

เอาไปใช้หรือแก้ต่อได้ตาม [MIT](LICENSE) ยกเว้นโลโก้ (`docs/logo/` และ `src/by.webp`) ถ้าช่วยคงบรรทัดเครดิตไว้ด้วยจะขอบคุณมาก ฟอนต์ Mitr และ Fredoka ใช้ตาม SIL Open Font License ([Mitr](src/fonts/OFL-Mitr.txt), [Fredoka](src/fonts/OFL-Fredoka.txt))

---

## English

**My Aura** turns a year of work with your AI into a story you tap through. At the end you tear open a pack and get the card of your class. The pictures above show made-up data and only one card; to try it, download this folder and open `docs/en.html`.

- **One page in one file.** It opens on a phone or a computer, and the page itself sends nothing anywhere.
- **One card out of ten.** It depends on what you used AI for that year. Which one is yours stays secret until you tear the pack. You can tilt it.
- **A picture and a video for your story**, 1080x1920 and about 18 seconds.
- **Music and the sound of tearing**, with an off button.

### Make your own

You need an AI that can read files on your computer (I use Claude Code) and Python 3.11 or newer. There is nothing else to install.

1. **Download this folder:** press **Code**, then **Download ZIP**, and unzip it.
2. **Get your year of chats**, only from what you use:
   - **Claude:** on a computer, Settings > Privacy > Export data. The link comes by email and expires after 24 hours.
   - **ChatGPT:** Settings > Data controls > Export data.
   - **Claude Code:** nothing to download, but by default it keeps only 30 days of history.
3. **Open your AI in this folder.** For Claude Code, open a terminal in the unzipped folder and type `claude`. Then tell it:

   ```text
   Read SKILL.md and make my recap of 2026. My chat export is at <path of the zip>
   ```

4. **Check before you share.** It asks your name and a few things about your year, then shows you the counts and the words it wrote. When they are right, open `out/index.html`.

With no export, you can tell your AI the numbers and stories yourself, or copy `data/sample.en.json` to `data/me.json` (it shows the names of all ten classes, so let your AI do it if you want the surprise), change it, and run `python3 build.py data/me.json out/index.html` (on Windows the command may be `python` or `py`).

### Good to know

- **Your data:** `titles.py` takes only chat titles and dates, on your computer. The AI you use then reads that list to sort it. Your files in `data/` are kept out of git.
- **Tried:** from start to finish with Claude Code, and in phone-sized browser windows.
- **Not tried:** other AIs, every phone, languages other than Thai and English, and a real export from Claude or ChatGPT. I tested with made-up files of the same shape. If yours can't be read, please open an issue.

### Credit

**Facebook page** [ติดบัฟ AI ขึ้นแรงค์ S+](https://www.facebook.com/1459073940633487) · made by แอดปลานิล

Use it and change it under [MIT](LICENSE), except the logos (`docs/logo/` and `src/by.webp`). Please keep the credit line if you can. Fonts Mitr and Fredoka: SIL Open Font License.
