// My Aura for chat apps. A tiny page holds only AURA = {...}; this file brings the look, the words and the one card it needs.
// Nothing from AURA is sent anywhere. The only thing asked of the network is one of ten card files.
(()=>{
const KINDS=@@kinds@@,ALL=@@words@@,CSS=@@css@@,BODY=@@body@@;
const src=document.currentScript?.src||'',BASE=src?src.slice(0,src.lastIndexOf('/')+1):'https://cdn.jsdelivr.net/gh/Rednoselittledog/my-aura@@@tag@@/web/';
const d=window.AURA,th=d?.lang!=='en',L=ALL[th?'th':'en'],say=(t,again)=>{document.body.innerHTML='';const p=document.createElement('p');p.textContent=t;p.style.cssText='font:18px/1.6 sans-serif;color:#43306B;max-width:22em;margin:18vh auto 0;padding:0 24px;text-align:center';document.body.append(p);if(again){const b=document.createElement('button');b.textContent=th?'ลองอีกครั้ง':'Try again';b.style.cssText='display:block;margin:20px auto;font:600 16px sans-serif;padding:12px 24px;border:0;border-radius:99px;background:#43306B;color:#FFF6E3';b.onclick=again;document.body.append(b)}};
document.documentElement.style.background='#E9E0FA';
if(!d||typeof d!=='object')return say('ข้อมูลในหน้านี้พิมพ์ผิดรูป เลยเปิดไม่ได้ ลองบอก AI ว่า "แก้ AURA ให้เป็น JavaScript ที่ถูกต้อง แล้วส่งหน้าเดิมมาใหม่"');
const str=(v,n=60)=>typeof v==='string'||typeof v==='number'?String(v).replace(/\\n/g,'\n').trim().slice(0,n):'',arr=v=>Array.isArray(v)?v:[],kind=k=>KINDS.includes(k=str(k).toLowerCase())?k:'';
// one line of the list is one thing the AI really saw: "kind title". They are counted here, never by the AI
const seen=new Set(),n={};for(const x of arr(d.list)){const s=Array.isArray(x)?x.join(' '):str(x,200),k=kind(s.split(/[\s:|,]+/)[0]),t=s.toLowerCase().replace(/\s+/g,' ');if(!k||!/[\p{L}\p{N}]/u.test(t.slice(k.length))||seen.has(t))continue;seen.add(t);n[k]=(n[k]||0)+1}
const total=seen.size,work=KINDS.filter(k=>n[k]).map(k=>({type:k,count:n[k]})).sort((a,b)=>b.count-a.count);
if(total<5)return say(th?`AI เห็นเรื่องของคุณแค่ ${total} เรื่อง ยังน้อยไปสำหรับรีแคป ลองเล่าให้มันฟังว่าปีนี้ใช้ AI ทำอะไรบ้าง แล้วให้ทำหน้านี้ใหม่`:`Your AI could see only ${total} things you did, too few for a recap. Tell it what you used AI for this year, then let it make this page again.`);
// the AI may write longer than it was told: cut at the end of a word. Thai marks above and below take no room
const room=(v,n)=>{v=str(v,200);const w=x=>[...x].filter(c=>!/\p{M}/u.test(c)).length;if(w(v)<=n)return v;let o='';for(const {segment:x} of new Intl.Segmenter(d.lang==='en'?'en':'th',{granularity:'word'}).segment(v)){if(w(o+x)>n)break;o+=x}return (o||v.slice(0,n)).replace(/[\s,(–-]+$/,'')};
const S=L.say,ICON={code:'layers',design:'brush',story:'clap',content:'layers',game:'hand',ask:'doc',study:'doc',system:'calendar',learn:'doc',write:'doc'};
const list=(v,min,max,f)=>{const a=arr(v).map(f).filter(Boolean).slice(0,max);return a.length>=min?a:[]};
const phases=list(d.shift,2,4,x=>kind(x[0])&&str(x[1])&&str(x[2])&&{type:kind(x[0]),when:room(x[1],20),text:room(x[2],38)});
let things=list(d.built,4,6,x=>kind(x[0])&&str(x[1])&&{type:kind(x[0]),icon:ICON[kind(x[0])],name:room(x[1],18),text:room(x[2],20)});if(things.length===5)things.pop();
const words=v=>list(v,2,3,x=>room(x,20)),yes=words(d.yes),no=words(d.no);
const habits=list(d.habits,2,3,(x,i)=>str(x[1])&&{icon:['again','lock','rest'].includes(x[0])?x[0]:['again','lock','rest'][i%3],name:room(x[1],18),text:room(x[2],40)});
// some assistants write their own name here
const own=/^(google\s*)?(gemini|bard|chat\s*gpt|gpt|open\s*ai|claude|anthropic|copilot|grok|ai|assistant|user|เจมินาย|แชทจีพีที|คลอด|ผู้ใช้|ผู้ช่วย)([\s\d.\-].*)?$/i,name=own.test(str(d.name))?'':room(d.name,14),pages=[{page:'cover',line:name?S.cover.replace('{name}',name):S.coverYou},{page:'level',line:S.level,note:S.note,intro:S.levelIntro}];
if(phases.length)pages.push({page:'shift',title:S.shift,note:S.note,intro:S.shiftIntro,phases});
if(things.length)pages.push({page:'built',title:S.built,note:'',intro:S.builtIntro,things});
if(yes.length&&no.length)pages.push({page:'taste',title:S.taste,yesWord:S.yes,noWord:S.no,intro:S.tasteIntro,yes,no});
if(habits.length)pages.push({page:'habits',title:S.habits,intro:S.habitsIntro,things:habits});
pages.push({page:'tease',line:S.tease},{page:'aura',before:S.before},{page:'summary',facts:[{value:total,label:S.seen},{value:work.length,label:S.kinds}],note:S.note});
const D={lang:th?'th':'en',music:'',name:name||S.me,year:str(d.year,4)||'2026',per:Math.max(1,Math.ceil(total/80)),yard:Math.max(1,60/work[0].count),work,pages,words:L.words,types:L.types,credit:L.credit,make:''};
const load=()=>{say(S.wait);const s=document.createElement('script');window.AURA_CARD=LOOK=>{s.remove();delete window.AURA_CARD;const y=document.createElement('style');y.textContent=CSS+(innerHeight<440?'html,body{height:auto}body{overflow:auto}#stage{height:660px}':'');document.head.append(y);document.documentElement.lang=D.lang;document.body.removeAttribute('style');document.body.innerHTML=BODY;app(LOOK,D)};
s.onerror=()=>{s.remove();say(S.fail,load)};s.src=BASE+(KINDS.indexOf(work[0].type)+1)+'.js';document.head.append(s)};load();
function app(LOOK,D){@@app@@}
})();
