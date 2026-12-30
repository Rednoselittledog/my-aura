<p align="center"><a href="https://my-aura-one.vercel.app"><img src="docs/banner.webp" width="100%" alt="My Aura รีแคปทั้งปีของคุณกับ AI โดยเพจ ติดบัฟ AI ขึ้นแรงค์ S+ และแอดปลานิล"></a></p>

<h3 align="center"><a href="https://my-aura-one.vercel.app">เปิดเว็บ my-aura-one.vercel.app</a></h3>

รีแคปทั้งปีของคุณกับ AI แตะดูทีละหน้า แล้วฉีกซองตอนจบเพื่อดูว่าได้การ์ดใบไหน · [English](#english)

1. กด **ก๊อปพรอมต์** ในเว็บ
2. ส่งให้ ChatGPT, Gemini หรือ Claude ที่ใช้อยู่ แล้วก๊อปคำตอบมา
3. กด **วางคำตอบ** รีแคปเปิดเลย

ใช้ฟรี ไม่ต้องสมัคร คำตอบที่วางอยู่ในเครื่องคุณ เว็บนับแค่ยอดรวมว่าเปิดกี่ครั้งและการ์ดแต่ละแบบออกกี่ใบ ไม่รู้ว่าใครเปิด

## <img src="docs/heads/inside.svg" width="420" alt="ข้างในมีอะไรบ้าง">

<img src="docs/1-story.webp" width="540" alt="รีแคปทั้งปีกับ AI แตะดูทีละหน้า ตัวอย่างหน้าใครวิ่งนำทั้งปี กับตู้หมุนคำถามที่เคยถาม">

มีหน้าเล่าเรื่อง 15 แบบ แต่ละคนได้แค่ไม่กี่หน้าที่เข้ากับปีของตัวเอง ทำพร้อมเพื่อนก็มักได้ไม่เหมือนกัน

<img src="docs/2-pack.webp" width="540" alt="ท้ายเรื่องมีซอง ต้องฉีกเอง ข้างในคือการ์ดอาชีพของคุณ">

ฉีกแล้วเอียงการ์ดเล่นได้ บันทึกเป็นภาพ หรือวิดีโอราว 18 วินาทีไว้ลงสตอรี่ก็ได้ มีเพลงกับเสียงฉีกซอง ปิดเสียงได้

<img src="docs/3-cards.webp" width="540" alt="การ์ดมี 10 แบบ เปิดให้ดูใบเดียว อีก 9 ใบคว่ำอยู่">

ได้ใบไหนขึ้นกับว่าปีนั้นคุณใช้ AI ทำอะไร ผมไม่บอกว่าอีก 9 ใบคืออะไร

## <img src="docs/heads/deep.svg" width="420" alt="อยากได้แบบละเอียด">

เว็บนับได้เท่าที่ AI จำได้หรือค้นเจอ ถ้าอยากนับจากประวัติแชทจริงในคอม เปิด Claude Code ในโฟลเดอร์ว่าง แล้ววางบรรทัดนี้

```text
อ่าน SKILL.md ใน https://github.com/Rednoselittledog/my-aura แล้วทำรีแคปปีนี้ให้หน่อย
```

มันจะขออนุญาตก่อนอ่านประวัติ แล้วทำจนเสร็จ คอมต้องมี Python 3.11 ขึ้นไป

## <img src="docs/heads/know.svg" width="420" alt="เรื่องที่ควรรู้ก่อน">

- **AI มองไม่เห็นแชทเก่า** พิมพ์บอกมันว่าปีนี้ใช้ทำอะไรบ้าง สองสามอย่างก็พอ แล้วขอคำตอบใหม่
- **ภาษา** หน้าเว็บมีไทยกับอังกฤษ ถ้าคุยกับ AI เป็นภาษาอื่น เรื่องของคุณจะเป็นภาษานั้น ส่วนหัวข้อจะเป็นอังกฤษ
- **ภาพข้างบน** ชื่อกับตัวเลขเป็นข้อมูลที่ผมแต่งขึ้น
- **เจอปัญหา** แจ้งใน [Issues](https://github.com/Rednoselittledog/my-aura/issues) ได้เลย

## <img src="docs/heads/credit.svg" width="420" alt="เครดิต">

แอดปลานิลทำเอง จากเพจ [ติดบัฟ AI ขึ้นแรงค์ S+](https://www.facebook.com/profile.php?id=61598343056367)

เอาไปใช้หรือแก้ต่อได้ตาม [MIT](LICENSE) ยกเว้นโลโก้ (`docs/logo/` และ `src/by.webp`) ถ้าช่วยคงบรรทัดเครดิตไว้ด้วยจะขอบคุณมาก ฟอนต์ทั้งหมดใช้ตาม SIL Open Font License ([Mitr](src/fonts/OFL-Mitr.txt), [Fredoka](src/fonts/OFL-Fredoka.txt), [Grenze Gotisch](site/fonts/OFL-Grenze-Gotisch.txt), [Pridi](site/fonts/OFL-Pridi.txt))

<details>
<summary><b>สำหรับคนที่อยากแก้โค้ด</b></summary>

- `site/` คือเว็บทั้งหมด เป็นไฟล์ธรรมดา ไม่ต้องลงอะไร
- `src/` คือหน้ารีแคป แก้แล้วสั่ง `python3 build.py --web site`
- `python3 check.py` เปิดรีแคปทุกหน้าแล้วจับคำที่เว้นวรรคผิด ลืมแปล หรือล้นจอ (ต้องมี playwright)
- `api/count.mjs` คือตัวนับยอดรวม

</details>

---

<a name="english"></a>

## <img src="docs/heads/en-make.svg" width="420" alt="Make your own">

### [Open my-aura-one.vercel.app](https://my-aura-one.vercel.app/#en)

Your year with AI as a story you tap through. At the end you tear open a pack and see which card you got.

1. Press **Copy the prompt** on the site.
2. Send it to the ChatGPT, Gemini or Claude you already use, and copy its answer.
3. Press **Paste the answer**. The recap opens.

It is free and needs no account. The answer you paste stays on your device. The site counts only totals: how many times it was opened and how often each card came up, never by whom.

**The thorough way.** To count your real chat history, open Claude Code in an empty folder and paste this. It asks before it reads anything, and needs Python 3.11 or newer.

```text
Read SKILL.md in https://github.com/Rednoselittledog/my-aura and make my recap of this year
```

**Good to know.** The site is in Thai and English. If you talk to your AI in another language, your own things stay in that language and the headings are in English. The names and numbers in the pictures above are made up.

Made by แอดปลานิล for the Facebook page [ติดบัฟ AI ขึ้นแรงค์ S+](https://www.facebook.com/profile.php?id=61598343056367). [MIT](LICENSE), except the logos (`docs/logo/` and `src/by.webp`).
