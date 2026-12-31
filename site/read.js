// Turn whatever was pasted into the data of a recap. Nothing here runs or shows the text, it is only read, letter by letter.
// It takes a reply with a code box, words around it, curly quotes, comments, a comma too many, or an end that was cut off.
const READ=(()=>{
const KINDS='code design story content game ask study system learn write'.split(' ');
const ALSO={coding:'code',app:'code',web:'code',dev:'code',art:'design',image:'design',scripts:'story',fiction:'story',post:'content',marketing:'content',games:'game',question:'ask',qa:'ask',research:'study',plan:'system',planning:'system',notes:'system',learning:'learn',writing:'write',translate:'write',translation:'write',
'โค้ด':'code','ดีไซน์':'design','ออกแบบ':'design','เรื่องเล่า':'story','ละคร':'story','คอนเทนต์':'content','เกม':'game','ถาม':'ask','หาข้อมูล':'ask','วิจัย':'study','จัดระบบ':'system','ระบบ':'system','เรียน':'learn','เรียนรู้':'learn','เขียน':'write'};
const kind=w=>{w=w.toLowerCase();return KINDS.includes(w)?w:ALSO[w]||''};
const CLOSE={'"':'"“”„‟','“':'"”“','”':'"”“','„':'"”“','«':'»',"'":"'‘’",'‘':"'’",'’':"'’",'`':'`'};
function loose(t,i){ // one object from t[i] on; what is missing at the end is closed
  const gap=()=>{for(;;){if(/[\s,;\u00a0\u200b\ufeff]/.test(t[i]||''))i++;else if(t.startsWith('/*',i)){const e=t.indexOf('*/',i);i=e<0?t.length:e+2}else if(t.startsWith('//',i)){const e=t.indexOf('\n',i);i=e<0?t.length:e+1}else return}};
  const text=()=>{const q=CLOSE[t[i++]];let o='';for(;i<t.length;i++){const c=t[i];if(c==='\\'){const n=t[++i];if(n==='u'){const h=t.slice(i+1,i+5);if(/^[\da-f]{4}$/i.test(h)){o+=String.fromCharCode(parseInt(h,16));i+=4}}else o+=n==='n'?'\n':n===undefined?'':n==='t'?' ':n}
    else if(q.includes(c)&&/^\s*([,:}\]\n]|\/[*/]|$)/.test(t.slice(i+1,i+40))){i++;return o}else o+=c}return o};
  const value=(deep)=>{gap();const c=t[i];if(c===undefined||deep>6)return'';if(c==='{'||c==='['){i++;const a=c==='[',o=a?[]:{};for(;;){gap();const e=t[i];if(e===undefined)return o;if(e==='}'||e===']'){i++;return o}const was=i;if(a){const v=value(deep+1);if(v!=='')o.push(v)}else{const k=CLOSE[e]?text():(t.slice(i).match(/^[^\s:=,{}[\]]+/)||[''])[0];if(!CLOSE[e])i+=k.length;gap();if(t[i]===':'||t[i]==='='){i++;const v=value(deep+1);if(k&&k!=='__proto__')o[k.toLowerCase()]=v}}if(i===was)i++}}
    if(CLOSE[c])return text();const w=(t.slice(i).match(/^[^,\]}\n]+/)||[''])[0];i+=w.length||1;return w.trim()};
  return value(0);
}
const line=x=>{ // "code login page @3", in any of the ways an AI may write it
  if(x&&typeof x==='object'&&!Array.isArray(x)){const m=x.month??x.at??'';x=[x.kind??x.type??x.category??'',x.title??x.name??x.text??'',m!==''?'@'+m:''].join(' ')}
  if(Array.isArray(x))x=x.join(' ');
  const m=String(x).slice(0,300).match(/^[\s\-*•"'“\d.)]*([\p{L}\p{M}]+)[\s:|,\-–]+(\S.*)$/u),k=m&&kind(m[1]);return k?k+' '+m[2].replace(/["'”,\s]+$/,''):''};
const FIELDS=['shift','built','yes','no','habits','words','odd','first','last','life'];
return raw=>{
  const t=String(raw||'').slice(0,200000).normalize('NFC');if(!t.trim())return{why:'empty'};
  let best=null,bare=false;
  const look=(o,deep)=>{if(!o||typeof o!=='object'||deep>3)return;if(Array.isArray(o.list)){bare||=!o.list.length;const list=o.list.map(line).filter(Boolean);if(list.length&&(!best||list.length>=best.list.length))best={...o,list}}for(const v of Object.values(o))if(!Array.isArray(v))look(v,deep+1)};
  let n=0;for(let i=t.indexOf('{');i>=0&&n<40;i=t.indexOf('{',i+1),n++)look(loose(t,i),0);
  if(!best){const list=t.split('\n').map(x=>/^[\s\-*•"'“\d.)]*(code|design|story|content|game|ask|study|system|learn|write)\b/i.test(x)?line(x):'').filter(x=>x&&x.length<90);if(list.length>1&&!/#my-aura/.test(t))best={list}}
  if(!best)return{why:/#my-aura/.test(t)?'prompt':bare||/มองไม่เห็นแชท|can.t see your other chats|พิมพ์มา 2-3 อย่าง|Type 2 or 3 things/.test(t)?'bare':t.includes('{')?'none':'talk'};
  const s=v=>typeof v==='string'?v.slice(0,80):'',d={lang:s(best.lang).replace(/[^\w-]/g,'').slice(0,12),name:s(best.name),again:s(best.again),year:'2026',list:best.list.slice(0,80),say:{}};
  for(const k of FIELDS)d[k]=Array.isArray(best[k])?best[k].slice(0,12):[];
  if(!d.lang)d.lang=/[ก-๙]/.test(d.list.join())?'th':'en';
  return{data:d};
};
})();
