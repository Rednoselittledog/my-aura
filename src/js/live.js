// ---------- sound on the page: it starts with the page where the browser lets it, else with the first tap; stops when the page is hidden, one button turns it off ----------
const snd=(()=>{const AC=window.AudioContext||window.webkitAudioContext,OC=window.OfflineAudioContext||window.webkitOfflineAudioContext;let ac,desk,made,laid={},off=false,n=0,drop=0;
 try{off=localStorage.getItem('aura-sound')==='off'}catch{}
 const song=async()=>{const s=atob(D.music.split(',')[1]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return{song:await new OC(2,1,44100).decodeAudioData(u.buffer)}};
 const make=()=>made??=(D.music?song().then(l=>{lay('song',l.song);return l}):TUNE.loops(OC,lay)).catch(()=>null);
 const tape=(c,a)=>{if(!(a instanceof Float32Array))return a;const b=c.createBuffer(1,a.length,TUNE.RATE);b.copyToChannel(a,0);return b},lay=(k,a)=>{laid[k]=a;if(desk&&!desk.all)desk.add(k,tape(ac,a))};
 const paint=()=>{const b=$('sound');b.setAttribute('aria-pressed',String(!off));b.ariaLabel=off?W.soundOn:W.soundOff;b.classList.toggle('off',off)};
 const fill=(c,l)=>{const b={};for(const k in l){b[k]=tape(c,l[k])}return b};
 function start(){if(off||!AC||!OC)return;ac??=window.AURA_SOUND||new AC();if(ac.state!=='running'&&!document.hidden)ac.resume();if(desk)return;make();
  desk=TUNE.desk(ac,fill(ac,laid),!!D.music);desk.out.gain.value=.8;const t=ac.currentTime+.04;desk.run(t);desk.scene(name(),t,.12)}
 const live=()=>desk&&!off&&ac.state==='running';
 return{start,paint,prepare(){if(off||!OC||!AC)return;setTimeout(make,60);/* the site opens this at the tap on Paste, as some phones let sound in only from there; elsewhere it plays by itself where it may */try{ac=window.AURA_SOUND||new AC();const on=()=>{if(ac.state==='running'&&!desk&&!document.hidden)start()};ac.addEventListener('statechange',on);if(ac.state!=='running')ac.resume().catch(()=>{});on()}catch{}},
 hello(){if(live())desk.hello(ac.currentTime+.005)},
 page(k,quiet){if(!desk)return;clearTimeout(drop);desk.scene(k,ac.currentTime);if(live()&&!quiet)desk.tap(ac.currentTime+.005,n++)},
 open(k){if(live())desk.open(k,ac.currentTime)},
 rip(d,k){if(live())desk.rip(d,k,ac.currentTime+.005)},
 // a second desk for the film: same tune, straight into the recording, and to the speakers only when sound is on
 async reel(){if(!AC||!OC)return null;const c=new AC();c.resume();if(ac)ac.suspend();const l=await make();if(!l){c.close();return null}const to=c.createGain(),tape=c.createMediaStreamDestination();to.connect(tape);if(!off)to.connect(c.destination);const d=TUNE.desk(c,fill(c,l),!!D.music,to);return{c,d,to,tape,end(){c.close();if(ac&&!off&&!document.hidden)ac.resume()}}},
 // the same, laid out ahead and worked out at once: the soundtrack of the film as numbers
 async track(rate){const l=OC&&await make();if(!l)return null;const c=new OC(2,Math.round(REEL.end*rate),rate),to=c.createGain();to.connect(c.destination);score(TUNE.desk(c,fill(c,l),!!D.music,to),to,0);return c.startRendering()},
 tear(){if(live())desk.tear(ac.currentTime+.01)},
 // the pack is open: hush, then everything comes in on the moment the front of the card shows
 rise(wait){if(!desk)return;const t=ac.currentTime;desk.scene('torn',t,.1);if(live())desk.flip(t+wait);if(!D.music)desk.run(t+wait);drop=setTimeout(()=>{desk.scene('aura',ac.currentTime,.05)},(wait-.06)*1000)},
 toggle(){off=!off;try{localStorage.setItem('aura-sound',off?'off':'on')}catch{}paint();if(!off)start();if(desk){desk.out.gain.setTargetAtTime(off?0:.8,ac.currentTime,.04);if(off)setTimeout(()=>off&&ac.suspend(),250)}},
 hide(){if(ac){if(document.hidden)ac.suspend();else if(!off)ac.resume()}}}})();
