// ---------- the music: one tune of our own, made from code. Every layer is drawn once as a loop, then only faders move ----------
// To use a real song: put a base64 data URI of it in "music" in DATA. It plays on every page in place of the layers.
const TUNE=(()=>{
 const BPM=108,S=60/BPM/4,BARS=8,LEN=BARS*16*S,RATE=32000,hz=m=>440*2**((m-69)/12);
 const CH=[[41,57,60,64,67],[38,57,60,64,65],[34,58,62,65,69],[36,58,62,65,67],[33,55,60,64,67],[34,58,62,65,67],[31,58,62,65,70],[36,58,60,64,67]];
 const LEAD=[[0,72,3],[3,74,3],[6,69,3],[10,72,2],[12,77,4],[16,76,4],[20,72,3],[23,69,3],[26,67,5],[32,74,3],[35,77,3],[38,74,2],[40,72,3],[43,69,3],[46,67,2],[48,67,3],[52,69,2],[54,70,2],[56,72,6],
  [64,76,3],[67,79,3],[70,76,3],[74,72,2],[76,74,4],[80,77,4],[84,74,3],[87,70,3],[90,74,5],[96,79,2],[98,77,2],[100,74,3],[103,70,3],[106,69,2],[108,70,3],[112,72,3],[115,76,3],[118,79,2],[120,76,2],[122,74,2],[124,72,4]];
 const at=(s,sw=.13)=>(s+(s%2?sw:0))*S;
 // one note: sines or triangles that ring and fade
 const note=(c,out,t,f,v,d,parts,type='sine',att=.004)=>{for(const [r,a,k] of parts){const o=c.createOscillator(),q=c.createGain();o.type=type;o.frequency.value=f*r;q.gain.setValueAtTime(0,t);q.gain.linearRampToValueAtTime(v*a,t+att);q.gain.exponentialRampToValueAtTime(1e-4,t+Math.max(att+.03,d*k));o.connect(q).connect(out);o.start(t);o.stop(t+Math.max(att+.05,d*k)+.02)}};
 const WOOD=[[1,1,1],[4,.22,.28],[9.8,.05,.09]],BELL=[[1,1,1],[2.76,.3,.5],[5.4,.1,.22]],SOFT=[[1,1,1],[2,.22,.6]];
 const noise=c=>{const b=c.createBuffer(1,c.sampleRate*2,c.sampleRate),d=b.getChannelData(0);let s=7;for(let i=0;i<d.length;i++){s=s*16807%2147483647;d[i]=s/1073741823-1}return b};
 const puff=(c,out,n,t,v,d,f,q=1,type='bandpass')=>{const s=c.createBufferSource(),b=c.createBiquadFilter(),e=c.createGain();s.buffer=n;b.type=type;b.frequency.value=f;b.Q.value=q;e.gain.setValueAtTime(0,t);e.gain.linearRampToValueAtTime(v,t+.003);e.gain.exponentialRampToValueAtTime(1e-4,t+d);s.connect(b).connect(e).connect(out);s.start(t,(t*.37)%1);s.stop(t+d+.02);return b};
 const PART={
  pad(c,o){CH.forEach((h,i)=>{for(const m of h.slice(1))for(const dt of[-4,5]){const x=c.createOscillator(),e=c.createGain(),t=i*16*S,d=16*S;x.type='triangle';x.frequency.value=hz(m);x.detune.value=dt;e.gain.setValueAtTime(0,t);e.gain.linearRampToValueAtTime(.05,t+.35);e.gain.setValueAtTime(.05,t+d-.1);e.gain.linearRampToValueAtTime(0,t+d+.35);x.connect(e).connect(o);x.start(t);x.stop(t+d+.4)}})},
  lead(c,o){for(const [s,m,l] of LEAD)note(c,o,at(s),hz(m),.32,.4+l*.1,WOOD)},
  // the same tune an octave up on small bells, only the first note of each half bar
  bell(c,o){for(const [s,m] of LEAD)if(s%8===0||s%16===12)note(c,o,at(s)+.004,hz(m+12),.2,1.3,BELL)},
  pluck(c,o){CH.forEach((h,i)=>[1,3,2,4,3,2,4,3].forEach((k,j)=>note(c,o,at(i*16+j*2),hz(h[k]+12),j%4?.2:.28,.36,[[1,1,1],[3,.12,.4]],'triangle')))},
  bass(c,o){CH.forEach((h,i)=>{for(const [s,k,l] of[[0,0,5],[6,12,2],[8,0,4],[13,7,2]])note(c,o,at(i*16+s),hz(h[0]+k+(h[0]<35?12:0)),.42,l*S*1.25,[[1,1,1],[2,.5,.75],[3,.24,.5],[4,.08,.3]],'sine',.008)})},
  kick(c,o){for(let b=0;b<BARS;b++)for(const s of b%4===3?[0,8,11]:[0,8]){const t=at(b*16+s),x=c.createOscillator(),e=c.createGain();x.frequency.setValueAtTime(135,t);x.frequency.exponentialRampToValueAtTime(50,t+.09);e.gain.setValueAtTime(0,t);e.gain.linearRampToValueAtTime(.5,t+.003);e.gain.exponentialRampToValueAtTime(1e-4,t+.24);x.connect(e).connect(o);x.start(t);x.stop(t+.26)}},
  snap(c,o,n){for(let b=0;b<BARS;b++){for(const s of[4,12]){const t=at(b*16+s);puff(c,o,n,t,1.1,.1,1900,1.2);puff(c,o,n,t+.011,.8,.08,2700,1.5)}if(b%4===3)puff(c,o,n,at(b*16+15),.5,.06,2300,2)}},
  shake(c,o,n){for(let s=0;s<BARS*16;s++)puff(c,o,n,at(s),s%4===2?.4:s%2?.12:.21,s%4===2?.07:.04,7200,.8,'highpass')}
 };
 const PAN={lead:.05,bell:.35,pluck:-.35,shake:.25,snap:-.12},WET={pad:.35,lead:.22,bell:.45,pluck:.3,snap:.16};
 async function loops(OC,on){const out={},one=async k=>{const tail=1.6,c=new OC(1,Math.ceil((LEN+tail)*RATE),RATE),n=noise(c),bus=c.createGain(),lp=c.createBiquadFilter();lp.type='lowpass';lp.frequency.value=k==='pad'?1100:k==='pluck'?3400:14000;bus.connect(lp).connect(c.destination);
   if(WET[k]){const v=c.createConvolver(),b=c.createBuffer(1,RATE*1.3,RATE),d=b.getChannelData(0),m=n.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=m[i*2%m.length]*Math.pow(1-i/d.length,3.2)*.9;v.buffer=b;const w=c.createGain();w.gain.value=WET[k];lp.connect(v).connect(w).connect(c.destination)}
   PART[k](c,bus,n);const r=await c.startRendering(),a=r.getChannelData(0),L=Math.round(LEN*RATE),z=new Float32Array(a.subarray(0,L));for(let i=L;i<a.length;i++)z[i-L]+=a[i]; // what still rings at the end rings on at the start
   out[k]=z;on?.(k,z)};
  // the first page's own layers first, side by side; the rest in twos, so a phone keeps its hands free
  const first=['pad','lead','shake'],rest=Object.keys(PART).filter(k=>!first.includes(k));await Promise.all(first.map(one));while(rest.length)await Promise.all(rest.splice(0,2).map(one));return out}
 // which layers a page wants, and how open the sound is
 const MIX={cover:{pad:.8,lead:.75,shake:.5},beat:{pad:.7,pluck:.9,shake:.6},level:{pad:.5,lead:.7,bass:.8,kick:.75,shake:.9},shift:{pad:.8,pluck:1,lead:.55,bass:.65,shake:.5},built:{pad:.5,lead:.75,bass:.85,kick:.8,snap:.7,shake:.8},series:{pad:.5,pluck:1,bass:.85,kick:.85,snap:.6,shake:.8,bell:.6},taste:{pad:.45,lead:.7,bass:.75,snap:.8,shake:.4},habits:{pad:.55,pluck:.8,lead:.7,bass:.85,kick:.8,snap:.7,shake:.8},
  bill:{pad:.4,pluck:1,bass:.8,snap:.8,shake:.9},race:{pad:.4,lead:.9,bass:1,kick:1,snap:.8,shake:1},weather:{pad:.9,bell:.7,pluck:.8,bass:.6,shake:.6},words:{pad:.8,bell:.9,pluck:.7,bass:.6,shake:.4},gacha:{pad:.5,lead:.7,bell:.7,bass:.8,kick:.7,snap:.8,shake:.7},climb:{pad:.6,lead:.8,pluck:.7,bass:.85,kick:.75,shake:.8},ends:{pad:1,lead:.8,bell:.6,pluck:.5,shake:.3},life:{pad:1,lead:.75,bell:.7,pluck:.6,bass:.4},
  tease:{pad:1.15,kick:.5,bell:.78,pluck:.42,f:1500},torn:{f:500},aura:{pad:.8,lead:.8,bell:1,pluck:.8,bass:.9,kick:.9,snap:.8,shake:.9},summary:{pad:.8,lead:.6,bell:.6,pluck:.6,bass:.6,shake:.4}};
 return{LEN,RATE,MIX,loops,hz,note,puff,noise,WOOD,BELL,SOFT,PAN,
 // the live desk. Works the same in a phone and in the offline check
 desk(c,bufs,song,to=c.destination){const out=c.createGain(),lp=c.createBiquadFilter(),squeeze=c.createDynamicsCompressor(),n=noise(c),fade={},src=[];lp.type='lowpass';lp.frequency.value=16000;out.gain.value=.8;squeeze.threshold.value=-14;squeeze.ratio.value=3;squeeze.attack.value=.006;squeeze.release.value=.18;lp.connect(out);out.connect(squeeze).connect(to);
  let T0=null,now_='cover';const lane=k=>{fade[k]=c.createGain();fade[k].gain.value=0;const p=c.createStereoPanner?.();if(p){p.pan.value=PAN[k]||0;fade[k].connect(p).connect(lp)}else fade[k].connect(lp)},want=q=>song?(now_==='torn'?0:now_==='tease'?.5:1):(MIX[now_]||MIX.level)[q]||0,
   play=(k,t,from=0)=>{const s=c.createBufferSource();s.buffer=bufs[k];s.loop=true;s.connect(fade[k]);s.start(t,from);src.push(s)};for(const k in bufs)lane(k);
  const D_={out,run(t){for(const s of src.splice(0))s.stop(t);T0=t;for(const k in bufs)play(k,t)},
  // a layer that was finished later falls in at the right place in the tune
  add(k,b,t=c.currentTime+.03){if(bufs[k])return;bufs[k]=b;lane(k);if(T0!=null)play(k,Math.max(t,T0),Math.max(0,t-T0)%LEN);fade[k].gain.setTargetAtTime(want(k),t,.3)},
  // the first tap answers at once, whatever is still being made
  hello(t){[65,69,72,77,81,84].forEach((m,i)=>note(c,out,t+i*.075,hz(m),.16+i*.008,.9,BELL));note(c,out,t,hz(41),.3,.7,SOFT);puff(c,out,n,t,.16,.5,2600,.7)},
  scene(k,t,slow=.35){now_=k;const m=MIX[k]||MIX.level;for(const q in fade){fade[q].gain.cancelScheduledValues(t);fade[q].gain.setTargetAtTime(want(q),t,slow)}lp.frequency.cancelScheduledValues(t);lp.frequency.setTargetAtTime(m.f||16000,t,slow)},
  open(k,t){lp.frequency.setTargetAtTime(1500+k*k*4400,t,.05)},
  // paper giving way under a finger: soft hiss as loud as the finger is fast, and one small crackle for every bit torn. No movement, no sound
  rip(d,k,t){if(!this.paper){const s=c.createBufferSource(),b=c.createBiquadFilter(),h=c.createBiquadFilter(),e=c.createGain();s.buffer=n;s.loop=true;b.type='bandpass';b.frequency.value=3200;b.Q.value=.6;h.type='highpass';h.frequency.value=900;e.gain.value=0;s.connect(b).connect(h).connect(e).connect(out);s.start(t);this.paper={b,e};this.left=0;this.at=t-.05}
   const p=this.paper,v=Math.min(1,d/Math.max(.008,Math.min(.06,t-this.at))/2.2);this.at=t;p.b.frequency.setTargetAtTime(2300+2600*k+1200*v,t,.02);p.e.gain.cancelScheduledValues(t);p.e.gain.setTargetAtTime(.075+.34*v,t,.012);p.e.gain.setTargetAtTime(0,t+.045,.022);
   this.left+=d;while(this.left>.0085){this.left-=.0085;const r=Math.random(),q=t+Math.random()*.03;puff(c,out,n,q,.4+.9*r*r+.3*v,.007+.02*Math.random(),1500+5200*Math.random()+1200*k,2.4);if(r>.86)puff(c,out,n,q,.8,.035,520+300*k,1.6)}
   const m=MIX.tease;for(const q in fade){const g0=song?.5:m[q]||0;fade[q].gain.cancelScheduledValues(t);fade[q].gain.setTargetAtTime(g0*.5,t,.04);fade[q].gain.setTargetAtTime(g0,t+.4,.35)}},
  tap(t,i=0){note(c,out,t,hz([77,79,81,84,86,84,81,79][i%8]),.13,.16,[[1,1,1],[2,.25,.5]])},
  tear(t){for(const [d,v,f0,f1] of[[.42,.5,900,5200],[.3,.22,3000,9000]]){const b=puff(c,out,n,t,v*.7,d,f0,.9);b.frequency.exponentialRampToValueAtTime(f1,t+d*.8)}for(let i=0;i<11;i++)puff(c,out,n,t+i*.028+(i%3)*.006,.2,.022,2600+i*330,3);for(let i=0;i<9;i++)note(c,out,t+.32+i*.13,hz([65,67,69,72,74,77,79,81,84][i]),.035+i*.009,.35,SOFT)},
  // t is the moment the front of the card shows
  flip(t){const b=puff(c,out,n,t-.5,.001,.6,500,.7);const g2=c.createGain(),s=c.createBufferSource(),f=c.createBiquadFilter();s.buffer=n;f.type='bandpass';f.Q.value=.8;f.frequency.setValueAtTime(400,t-.55);f.frequency.exponentialRampToValueAtTime(4200,t);f.frequency.exponentialRampToValueAtTime(900,t+.35);g2.gain.setValueAtTime(0,t-.55);g2.gain.linearRampToValueAtTime(.2,t-.04);g2.gain.exponentialRampToValueAtTime(1e-4,t+.4);s.connect(f).connect(g2).connect(out);s.start(t-.55);s.stop(t+.45);
   [53,60,65,69,72,76,79].forEach((m,i)=>note(c,out,t+i*.012,hz(m),.1,2.2,SOFT));[84,88,91,96,100].forEach((m,i)=>note(c,out,t+.05+i*.06,hz(m),.07,1.5,BELL))}};return D_}}
})();
