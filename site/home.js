(()=>{
const $=i=>document.getElementById(i);
const PROMPT={
th:`ค้นแชทเก่าของฉันในปี 2026 ว่าฉันใช้ AI ทำอะไรบ้าง ค้นหลายรอบด้วยคำต่าง ๆ และใช้ความจำที่มีเกี่ยวกับฉันด้วย หาให้ได้มากที่สุด

แล้วตอบเป็น JSON ก้อนเดียวในกล่องโค้ดตามแบบนี้ ฉันจะก๊อปไปวางในเว็บ My Aura เอง ไม่ต้องเขียนเว็บ ไม่ต้องสร้างไฟล์ และไม่ต้องพิมพ์อะไรนอกกล่อง

{"lang":"","name":"","list":[],"shift":[],"built":[],"yes":[],"no":[],"habits":[],"words":[],"again":"","odd":[],"first":[],"last":[],"life":[]}

ก่อนอื่น เช็กว่าเห็นแชทอื่นของฉัน หรือมีความจำเกี่ยวกับฉันไหม แชทนี้กับข้อความนี้ไม่นับ
- เห็น แม้แค่เรื่องเดียว: ทำ JSON เลย ไม่ต้องถามอะไรฉัน
- ไม่เห็นเลย: ไม่ต้องทำ JSON พิมพ์แค่นี้ "ฉันมองไม่เห็นแชทอื่นของคุณ เปิดความจำ (Memory) ในการตั้งค่าก่อน แล้วส่ง prompt นี้อีกครั้งในแชทใหม่" ถ้าคุณคือ Gemini ให้ต่อท้ายว่า "ไปที่ เมนู > รูปโปรไฟล์ > Personal Intelligence"

กฎ
- ใส่เฉพาะเรื่องที่เห็นจริง ห้ามเดา ช่องไหนไม่มีหรือได้ไม่ถึงจำนวนที่บอก ให้เว้นว่างแบบเดิม
- เรื่องสุขภาพ เงิน ความรัก การหางาน และการย้ายประเทศ ใส่แค่คำกว้าง ๆ และเฉพาะใน list กับ life เช่น "ask เรื่องความรัก" "write เรซูเม่สมัครงาน" ห้ามมีชื่อโรค ยา อาการ ผลตรวจ อวัยวะ จำนวนเงิน หนี้ วีซ่า ชื่อคน หรือชื่อบริษัท สุขภาพไม่เกิน 3 บรรทัด ไม่ใส่เดือน ถ้าเป็นวิชาเรียน งานวิจัย หรือแอปที่ทำ ใส่ชื่อได้ตามปกติ
- ไม่ใส่งานลูกค้า การทำร้ายตัวเอง การกินผิดปกติ การถูกทำร้าย และเรื่องของคนอื่น ไม่ต้องบอกว่าไม่ได้ใส่อะไร

แต่ละช่อง
lang: รหัสภาษาที่ฉันพิมพ์คุยบ่อยที่สุด เช่น th en และเขียนทุกช่องเป็นภาษานั้น
name: ชื่อฉัน ไม่ใช่ชื่อ AI
list: ทุกเรื่องที่เห็น บรรทัดละเรื่อง ไม่เกิน 60 เขียนแบบ "code หน้าล็อกอิน @3" คือ ชนิด ชื่อสั้น ๆ @เลขเดือน ไม่รู้เดือนไม่ต้องใส่ @
ชนิดเลือกจากคำอังกฤษ 10 คำนี้ตามว่าทำไปเพื่ออะไร: code เว็บ แอป เครื่องมือ | design รูป โลโก้ | story บท คลิป นิยาย | content โพสต์ การตลาด | game เกม | ask ถามหาคำตอบ | study วิจัย ข้อมูล | system วางแผน จดโน้ต | learn เรียน ฝึก | write เอกสาร แปล
shift: 2-4 ช่วงของปี ใส่เมื่อรู้เดือนจริง แบบ ["ชนิด","ม.ค. - มี.ค.","ทำอะไร ไม่เกิน 35 ตัว"]
built: 4 หรือ 6 งานที่ฉันลงมือทำ แบบ ["ชนิด","ชื่อ ไม่เกิน 16 ตัว","คืออะไร ไม่เกิน 18 ตัว"]
yes, no: 2-3 อย่างที่ฉันเคยบอกว่าชอบ และไม่ชอบ ไม่เกิน 18 ตัว
habits: 2-3 นิสัยที่เห็นจริง แบบ ["again","ชื่อ ไม่เกิน 18 ตัว","เห็นจากอะไร ไม่เกิน 35 ตัว"] คำแรกคือ again แก้จนพอใจ, lock มีกฎตายตัว, rest พักแล้วกลับมา
words: 5-8 คำที่ซ้ำใน list ตั้งแต่ 2 บรรทัด สะกดเหมือนใน list
again: คำเดียวที่ซ้ำใน list ตั้งแต่ 3 บรรทัด
odd: 2-5 คำถามแปลกหรือน่ารักที่ฉันถามจริง แบบ ["คำถาม ไม่เกิน 40 ตัว","มี.ค."]
first, last: เรื่องแรกและเรื่องล่าสุดที่รู้เดือนจริง ต้องคนละเรื่อง แบบ ["ม.ค.","เรื่องอะไร ไม่เกิน 30 ตัว"]
life: 1-3 เรื่องใหญ่ในชีวิตที่เห็นชัดว่าฉันเจอเองปีนี้ แบบ ["job",3] คือ คำอังกฤษกับเลขเดือน ไม่รู้เดือนไม่ต้องใส่ เลือกได้แค่ 7 คำนี้: job หางาน | money เรื่องเงิน | love ความรัก | home ย้ายบ้าน | country ย้ายประเทศ | exam สอบ | tired เหนื่อยกับงาน

#my-aura`,
en:`Search my past chats from 2026. What did I use AI for? Search several times with different words, use your memory of me too, and find as much as you can.

Then answer with one JSON object in a code box, in the shape below. I will paste it into the My Aura site myself, so don't build a page, don't make a file and don't type anything outside the box.

{"lang":"","name":"","list":[],"shift":[],"built":[],"yes":[],"no":[],"habits":[],"words":[],"again":"","odd":[],"first":[],"last":[],"life":[]}

First check: can you see any other chat of mine, or any memory about me? This chat and this message don't count.
- Yes, even if it is only one thing: make the JSON right away. Don't ask me anything.
- Nothing at all: make no JSON. Say only this: "I can't see your other chats. Turn on Memory in the settings, then send this prompt again in a new chat." If you are Gemini, add: "Go to Menu > profile picture > Personal Intelligence."

Rules
- Put in only what you really saw. Never guess. Leave a field empty, as it is, when you have nothing for it or fewer than it asks for.
- Health, money, love, job hunting and moving country go in only as broad words, and only in list and life, like "ask about love" or "write a resume". No condition, medicine, symptom, test result, body part, amount, debt, visa, or name of a person or company. Health: 3 lines at most, no month. A course, research project or app keeps its title.
- Leave out work for clients, self-harm, eating disorders, abuse, and anything about other people. Don't say that you left anything out.

Fields
lang: the code of the language I type in most, like en or th. Write every field in that language.
name: my name, not the name of an AI
list: everything you saw, one line each, 60 at most, like "code login page @3": kind, short title, @number of the month. No @ when you don't know the month.
Pick the kind from these ten words by what the thing was for: code apps, sites, tools | design pictures, logos | story scripts, clips, fiction | content posts, marketing | game games | ask looking for an answer | study research, data | system planning, notes | learn lessons, practice | write documents, translation
shift: 2-4 parts of the year, only when you know the months, like ["kind","Jan - Mar","what I did, 35 letters at most"]
built: 4 or 6 things I worked on, like ["kind","name, 16 letters at most","what it is, 18 letters at most"]
yes, no: 2-3 things I said I like, and that I don't, 18 letters at most
habits: 2-3 habits you really saw, like ["again","name, 18 letters at most","how you saw it, 35 letters at most"]. The first word is again (redo it until it is right), lock (fixed rules) or rest (leave it and come back).
words: 5-8 words that come up in 2 or more lines of list, spelled as they are there
again: the one word that comes up in 3 or more lines of list
odd: 2-5 strange or cute things I really asked, like ["the question, 40 letters at most","Mar"]
first, last: the first and the latest thing whose month you know, two different ones, like ["Jan","what it was, 30 letters at most"]
life: 1-3 big things in life that I plainly went through myself this year, like ["job",3]: the word and the number of the month, or no month if you don't know it. Only these 7 words: job (looking for one) | money | love | home (moving) | country (moving) | exam | tired (from work)

#my-aura`};
const WORDS={
th:{line:'ให้ AI สรุปทั้งปีของคุณ\nแล้วเปิดซองดูว่าได้การ์ดใบไหน',pack:'ซองการ์ดของคุณ',ready:n=>`ซองของ${/^[฀-๿]/.test(n)?'':' '}${n}${/[฀-๿]$/.test(n)?'':' '}มาแล้ว`,mine:n=>n,copy:'1. ก๊อป prompt',copied:'ก๊อปแล้ว',how:'ส่งให้ AI ที่คุณใช้ แล้วก๊อปคำตอบมา',paste:'2. วางคำตอบ',keep:'คำตอบไม่ออกจากเครื่องคุณ',terms:'ข้อกำหนด',lang:'English',to:'en',shut:'กลับ',more:'เปิดรีแคปเมื่อกี้อีกครั้ง',
 box:'แตะค้างในช่องนี้ แล้วกดวาง',here:'วางคำตอบของ AI ในช่องนี้',empty:'ยังไม่ได้ก๊อปคำตอบมา',none:'อ่านไม่ออก\nก๊อปคำตอบของ AI มาใหม่ทั้งกล่อง',prompt:'นี่คือ prompt ส่งให้ AI ก่อน\nแล้วก๊อปคำตอบมาวาง',bare:'AI มองไม่เห็นแชทเก่าของคุณ\nเปิดความจำให้มันก่อน',talk:'ในนี้ยังไม่มีกล่องคำตอบ\nAI อาจมองไม่เห็นแชทเก่า',
 mem:[['Gemini','เมนู > รูปโปรไฟล์ > Personal Intelligence > ความทรงจำ','ใช้บัญชีส่วนตัว และเปิดเก็บกิจกรรมไว้ด้วย'],['ChatGPT','Settings > Personalization > Memory'],['Claude','เปิดความจำกับการค้นแชทเก่าใน Settings']],then:'แล้วส่ง prompt อีกครั้งในแชทใหม่',self:'ก๊อปเองได้จากช่องนี้',best:'เปิดในเบราว์เซอร์ดีสุด\nในแอปนี้โหลดรูปกับวิดีโอไม่ได้',menu:'หรือแตะ ⋯ ขวาบน เลือกเปิดในเบราว์เซอร์',link:'ก๊อปลิงก์',link2:'ก๊อปลิงก์ไปเปิดในเบราว์เซอร์',put:'ก๊อปแล้ว ไปวางในเบราว์เซอร์ได้เลย',in:'ทำในนี้ต่อ',say:'แอปนี้บันทึกไฟล์ไม่ได้\nก๊อปลิงก์ไปเปิดในเบราว์เซอร์\nแล้วรีแคปนี้จะตามไป',mind:'ลิงก์นี้มีคำตอบของคุณ อย่าส่งให้คนอื่น',fail:'เปิดไม่ได้ เช็กเน็ตแล้วกดอีกครั้ง'},
en:{line:'Your AI sums up your year.\nOpen the pack to see your card.',pack:'Your card pack',ready:n=>`${n}, your pack is here`,mine:n=>n+'’s',copy:'1. Copy the prompt',copied:'Copied',how:'Send it to your AI, copy its answer',paste:'2. Paste the answer',keep:'Answers stay on your device',terms:'Terms',lang:'ไทย',to:'th',shut:'Back',more:'Open my recap again',
 box:'Press and hold here, then paste',here:'Paste your AI’s answer here',empty:'You haven’t copied an answer yet',none:'I can’t read that. Copy the whole box from your AI again',prompt:'That is the prompt. Send it to your AI, then paste its answer',bare:'Your AI can’t see past chats.\nTurn on its memory first',talk:'There is no answer box in this.\nYour AI may not see past chats',
 mem:[['Gemini','Menu > profile picture > Personal Intelligence > Memory','Personal account only, with Keep Activity on'],['ChatGPT','Settings > Personalization > Memory'],['Claude','Settings: turn on memory and chat search']],then:'Then send the prompt in a new chat',self:'Copy it from this box',best:'Works best in your browser.\nThis app can’t download the video.',menu:'Or tap ⋯ at the top, open in browser',link:'Copy the link',link2:'Copy link for your browser',put:'Copied. Paste it in your browser',in:'Go on in here',say:'This app can’t save files.\nCopy the link, then open it\nin your browser. Your recap\ncomes along',mind:'This link holds your answer. Keep it to yourself',fail:'It didn’t open. Check your connection and press again'}};
// one more for a total: "open", or the number of a card. Nothing else is ever sent, and the page doesn't care whether it arrives
const count=what=>{try{fetch('api/count',{method:'POST',body:what,keepalive:true,credentials:'omit',referrerPolicy:'no-referrer'}).catch(()=>{})}catch{}};
let L,W;
const thai=()=>navigator.languages?.some(x=>/^th/i.test(x))||/Bangkok/.test(Intl.DateTimeFormat().resolvedOptions().timeZone||'');
const words=()=>{const h=location.hash.slice(1).split('&')[0];L=h==='th'||h==='en'?h:thai()?'th':'en';W=WORDS[L];document.documentElement.lang=L;for(const k of['line','copy','how','paste','keep','terms','lang','shut','more'])$(k).textContent=W[k];$('lang').lang=W.to;$('lang').href='#'+W.to;$('terms').href='terms.html#'+L;$('box').placeholder=W.box;$('pack').setAttribute('aria-label',W.pack)};
words();addEventListener('hashchange',words);
// in place, so that Back never walks through languages
$('lang').onclick=e=>{e.preventDefault();history.replaceState(history.state,'',$('lang').href);words();if(inside)stay()};
const step=n=>{$('copy').classList.toggle('now',n===1);$('paste').classList.toggle('now',n===2)};
// the AI saw no past chats: where its memory is turned on. The next thing to press is Copy again
const tell=why=>{const on=why==='bare'||why==='talk';$('say').textContent=W[why];$('mem').hidden=!on;if(!on)return;$('copy').textContent=W.copy;step(1);
  $('mem').replaceChildren(...W.mem.map(([ai,way,also])=>{const p=document.createElement('p'),b=document.createElement('b');b.textContent=ai;p.append(b,way);if(also){const i=document.createElement('small');i.textContent=also;p.append(i)}return p}),Object.assign(document.createElement('p'),{textContent:W.then}))};
const sheet=(say,text)=>{$('say').textContent=say;$('mem').hidden=true;$('box').value=text||'';$('box').readOnly=!!text;$('sheet').hidden=false;$('box').focus();if(text)$('box').select()};
$('shut').onclick=()=>{$('sheet').hidden=true};
const put=async t=>{let ok=false;
  try{await navigator.clipboard.writeText(t);ok=true}catch{ // older browsers and pages inside other apps
    const a=document.createElement('textarea');a.value=t;a.readOnly=true;a.style.cssText='position:fixed;left:0;top:0;opacity:0;font-size:16px';document.body.append(a);a.select();a.setSelectionRange(0,t.length);try{ok=document.execCommand('copy')}catch{}a.remove()}
  return ok};
$('copy').onclick=async()=>{
  if(inside)return copyLink();
  const t=PROMPT[L];if(!await put(t))return sheet(W.self,t);
  $('copy').textContent=W.copied;step(2);early()};
// the big parts are fetched while the person is away with their AI
let soon;const early=()=>{if(soon)return;soon=document.createElement('link');soon.rel='prefetch';soon.as='script';soon.href='web/aura.js';document.head.append(soon)};
// sound has to be asked for inside a tap, so it is opened at Paste and handed to the recap. A browser that says no is asked again there at the next tap
const sound=()=>{try{const A=window.AudioContext||window.webkitAudioContext;if(A)(window.AURA_SOUND??=new A()).resume().catch(()=>{})}catch{}};
// ---------- a page opened inside another app (Instagram, Facebook, LINE and so on): files can't be saved there, so it says so first and helps the person move on ----------
const UA=navigator.userAgent,APP=/Instagram|Barcelona|FBA[NV]|FB_IAB|IABMV|\bLine\/|MicroMessenger|BytedanceWebview|musical_ly|TikTok|Twitter|Snapchat|; wv\)/.test(UA);
// An answer that is there already moves along behind the #, the part of an address that no server is ever sent. It is taken out of the address as soon as it has been read
const b64=u=>{let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'')},un64=s=>Uint8Array.from(atob(s.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0));
const small=async d=>{const s=JSON.stringify(d);try{return'z'+b64(new Uint8Array(await new Response(new Blob([s]).stream().pipeThrough(new CompressionStream('deflate-raw'))).arrayBuffer()))}catch{return'j'+b64(new TextEncoder().encode(s))}};
const big=async c=>{const u=un64(c.slice(1));if(c[0]==='j')return new TextDecoder().decode(u);const r=new Blob([u]).stream().pipeThrough(new DecompressionStream('deflate-raw')).getReader(),d=new TextDecoder();let t='';for(;;){const {done,value}=await r.read();if(done)return t+d.decode();t+=d.decode(value,{stream:true});if(t.length>2e5)throw 0}};
let along='',inside=APP;const tail=(end='')=>'#'+L+(along?'&a='+along+end:''),base=location.origin+location.pathname;
// the first page inside another app: a browser is best, and how to get there. "Go on in here" gives the usual page back
const stay=()=>{$('line').textContent=W.best;$('copy').textContent=W.link2;$('how').textContent=W.menu;$('how').style.whiteSpace='pre-line';$('paste').hidden=true;$('in').textContent=W.in;$('in').hidden=false;$('more').hidden=true;step(1)};
const copyLink=async()=>{const u=base+tail();if(!await put(u))return sheet(W.self,u);$('how').textContent=W.put+(along?'\n'+W.mind:'')};
$('in').onclick=()=>{inside=false;$('in').hidden=true;$('paste').hidden=false;$('how').style.whiteSpace='';words();step(1);$('more').hidden=!history.state?.data};
let busy=false;
// the pack isn't a button of its own: a tap shakes it and points at the one to press
$('pack').onclick=()=>{const p=$('pack');if(busy)return;p.classList.remove('open');void p.offsetWidth;p.classList.add('open');setTimeout(()=>busy||p.classList.remove('open'),1500);document.querySelector('.go.now').animate?.([{transform:'none'},{transform:'scale(1.05)'},{transform:'none'}],{duration:420,iterations:2,easing:'ease-in-out'})};
// once the answer is in, the pack is this person's: their name goes where "My" was, as big as it fits
const own=data=>{
  const n=String(data.name||'').trim().replace(/\s+/g,' ');if(!n)return;
  const w=$('who');w.textContent=W.mine(n);$('my').style.display='none';w.hidden=false;
  const room=$('slot').clientWidth,fit=()=>room/w.scrollWidth;let k=fit();
  if(k<.5&&n.includes(' ')){w.textContent=W.mine(n.split(' ')[0]);k=fit()}
  if(k<.3){w.textContent=[...n].slice(0,18).join('')+'…';k=fit()}
  if(k<1)w.style.fontSize=parseFloat(getComputedStyle(w).fontSize)*k*.97+'px';
  $('pack').classList.add('mine');$('how').textContent=W.ready(w.textContent===W.mine(n)?n:n.split(' ')[0])};
// Back, the house on every page and a reload all work through this tab's own history: the first page is one step in it, the recap the next.
// The answer waits there so that it can be opened again; it goes when the tab is closed, and is sent nowhere
const show=(data,back,moved)=>{
  busy=true;$('sheet').hidden=true;$('box').value='';$('panel').inert=true;if(!back){own(data);$('pack').classList.add('open')}
  window.AURA=structuredClone(data);window.AURA_HOME=()=>history.back();
  let id=7;for(const c of JSON.stringify(data))id=(id*31+c.charCodeAt(0))>>>0;
  // called by web/aura.js when the recap is on the screen. The same recap opened again in this tab is not counted twice
  window.AURA_OPENED=n=>{const was=history.state?.seen||[];if(!moved&&!was.includes(id))count(String(n));const now={home:1,seen:[...new Set([...was,id])].slice(-20),data};if(!back){history.replaceState(now,'');history.pushState({...now,open:1},'')}};
  // inside another app the recap offers the way out where it would have saved a file. The answer stands in the address only while that is on the screen
  if(APP)small(data).then(c=>{along=c;window.AURA_MOVE={say:W.say,tip:W.mind,link:W.link,
    copy:async()=>{const ok=await put(base+tail('&end'));return ok?W.put+'\n'+W.mind:W.menu},at:on=>history.replaceState(history.state,'',on?tail('&end'):'#'+L)}});
  const s=document.createElement('script');s.src='web/aura.js';s.onerror=()=>{s.remove();busy=false;$('pack').classList.remove('open');$('panel').inert=false;$('how').textContent=W.fail;step(2)};
  // long enough to read the name on the pack; the file is fetched meanwhile
  if(!back)early();setTimeout(()=>document.head.append(s),back?0:1500)};
const take=text=>{if(busy)return true;const r=READ(text);if(!r.data)return r.why;show(r.data);return true};
addEventListener('popstate',e=>{if(!!e.state?.open!==!!window.AURA)location.reload()});
$('more').hidden=!history.state?.data;$('more').onclick=()=>{sound();if(!busy)show(history.state.data)};
$('paste').onclick=async()=>{
  sound();
  let t=null;try{t=await navigator.clipboard.readText()}catch{}
  if(t===null)return sheet(W.here);
  const r=take(t);if(r!==true){sheet(W[r]);tell(r);window.AURA_SOUND?.suspend()}};
$('box').addEventListener('paste',sound);
$('box').addEventListener('input',()=>{if($('box').readOnly)return;const t=$('box').value;if(!t.trim())return;const r=take(t);if(r!==true)tell(r)});
// somebody who comes from inside another app, with an answer. They were counted there
const came=location.hash.match(/&a=([\w-]*)(&end)?/);
if(location.search||came)history.replaceState({...history.state,...(came?{home:1}:{})},'',location.pathname+'#'+L);
if(!history.state?.home){count('open');history.replaceState({...history.state,home:1},'')}
if(history.state?.open)show(history.state.data,true);
else if(came?.[1])big(came[1]).then(t=>{const r=READ(t);if(!r.data||busy)return;if(inside)$('in').click();if(came[2])window.AURA_AT='summary';show(r.data,false,true)}).catch(()=>{});
else if(inside){stay();const d=history.state?.data;if(d)small(d).then(c=>{along=c})}
})();
