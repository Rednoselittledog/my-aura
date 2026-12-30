// ---------- sound on the page: starts at the first tap, stops when the page is hidden, one button turns it off ----------
const snd=(()=>{const AC=window.AudioContext||window.webkitAudioContext,OC=window.OfflineAudioContext||window.webkitOfflineAudioContext;let ac,desk,made,off=false,n=0,drop=0;
 try{off=localStorage.getItem('aura-sound')==='off'}catch{}
 const song=async()=>{const s=atob(D.music.split(',')[1]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return{song:await new OC(2,1,44100).decodeAudioData(u.buffer)}};
 const make=()=>made??=(D.music?song():TUNE.loops(OC)).catch(()=>null);
 const paint=()=>{const b=$('sound');b.setAttribute('aria-pressed',String(!off));b.ariaLabel=off?W.soundOn:W.soundOff;b.classList.toggle('off',off)};
 const fill=(c,l)=>{const b={};for(const k in l){if(l[k] instanceof Float32Array){b[k]=c.createBuffer(1,l[k].length,TUNE.RATE);b[k].copyToChannel(l[k],0)}else b[k]=l[k]}return b};
 async function start(){if(off||!AC||!OC)return;if(ac){if(ac.state!=='running'&&!document.hidden)ac.resume();return}ac=new AC();ac.resume();const l=await make();if(!l)return;
  desk=TUNE.desk(ac,fill(ac,l),!!D.music);desk.out.gain.value=off?0:.8;const t=ac.currentTime+.04;desk.run(t);desk.scene(name(),t,.25)}
 const live=()=>desk&&!off&&ac.state==='running';
 return{start,paint,prepare(){if(!off&&OC)setTimeout(make,1200)},
 page(k,quiet){if(!desk)return;clearTimeout(drop);desk.scene(k,ac.currentTime);if(live()&&!quiet)desk.tap(ac.currentTime+.005,n++)},
 open(k){if(live())desk.open(k,ac.currentTime)},
 rip(d,k){if(live())desk.rip(d,k,ac.currentTime+.005)},
 // a second desk for the film: same tune, straight into the recording, and to the speakers only when sound is on
 async reel(){if(!AC||!OC)return null;const c=new AC();c.resume();if(ac)ac.suspend();const l=await make();if(!l){c.close();return null}const to=c.createGain(),tape=c.createMediaStreamDestination();to.connect(tape);if(!off)to.connect(c.destination);const d=TUNE.desk(c,fill(c,l),!!D.music,to);return{c,d,to,tape,end(){c.close();if(ac&&!off&&!document.hidden)ac.resume()}}},
 tear(){if(live())desk.tear(ac.currentTime+.01)},
 // the pack is open: hush, then everything comes in on the moment the front of the card shows
 rise(wait){if(!desk)return;const t=ac.currentTime;desk.scene('torn',t,.1);if(live())desk.flip(t+wait);if(!D.music)desk.run(t+wait);drop=setTimeout(()=>{desk.scene('aura',ac.currentTime,.05)},(wait-.06)*1000)},
 toggle(){off=!off;try{localStorage.setItem('aura-sound',off?'off':'on')}catch{}paint();if(!off)start();if(desk){desk.out.gain.setTargetAtTime(off?0:.8,ac.currentTime,.04);if(off)setTimeout(()=>off&&ac.suspend(),250)}},
 hide(){if(ac){if(document.hidden)ac.suspend();else if(!off)ac.resume()}}}})();
