// ---------- a film of the best part, 720 x 1280, about 18 seconds: the pack is torn, the card comes out and turns, then the overview stays ----------
let cancelFilm=null;
const REEL={tear:1.6,open:3.1,over:8.2,end:18.4};
async function film(){const p=$('shot').querySelector('p'),AVC=['video/mp4;codecs=avc1.640028,mp4a.40.2','video/mp4;codecs=avc1.42E01F,mp4a.40.2','video/mp4','video/webm;codecs=vp9,opus','video/webm'],type=window.MediaRecorder&&canvas(2,2).captureStream&&AVC.find(t=>MediaRecorder.isTypeSupported(t));
 if(!type){sheet(document.createElement('span'),W.nofilm);return}if(reel)return;
 const w=720,h=1280,c=canvas(w,h),k=8,sheets={},o0=[cut,cutDir,quick,openT,intro];let stop=false,frame_=0;cancelFilm=()=>{stop=true};sheet(c,W.filming.replace('{n}',Math.round(REEL.end)));reel=true;
 const away=()=>{if(document.hidden)$('close').click()};document.addEventListener('visibilitychange',away);let S=null,rec=null;
 try{await loadCard();
  // the front is alive: it is painted afresh for every picture of the film. Back and shadow are painted once, with 8 units of air
  const front=faceMaker(k);
  sheets.back=canvas(92*k,123*k);onto(sheets.back,1,1,10,()=>{g.scale(k,k);g.translate(8,8);g.drawImage(stage.querySelector('[data-back]'),0,0,76,107)});
  sheets.plate=canvas(92*k,123*k);onto(sheets.plate,1,1,10,()=>{g.scale(k,k);g.translate(8,8);g.shadowColor='rgba(20,20,60,.4)';g.shadowBlur=40;g.shadowOffsetY=20;g.fillStyle=LOOK.deep;PLATE();g.fill()});
  S=await snd.reel();if(stop)return;
  // the card at (x,y): u canvas units a card unit, tr turn in degrees, lx ly lean, sh where the light runs
  const card=(x,y,u,tr,lx,ly,rot,sh)=>{const cs=Math.cos(tr*Math.PI/180),sx=Math.max(.012,Math.abs(cs)),pic=(q,dx=0,dy=0)=>g.drawImage(sheets[q],-8+dx,-8+dy,92,123);g.save();g.translate(x,y);g.rotate(rot);g.transform(sx*(1-.03*Math.abs(lx)),lx*.03,0,1,0,0);g.scale(u,u);g.translate(-38,-53.5);
   pic('plate');
   if(cs<0)pic('back');else{g.drawImage(front(draw.T,lx*.5,ly*.5),-BOX[0],-BOX[1],BOX[2],BOX[3]);if(sh>-.4&&sh<1.4){g.save();PLATE();g.clip();g.globalCompositeOperation='screen';const X=lerp(-40,116,sh),v=g.createLinearGradient(X-22,0,X+22,30);v.addColorStop(0,'rgba(255,255,255,0)');v.addColorStop(.35,'rgba(255,190,230,.22)');v.addColorStop(.5,'rgba(255,255,255,.55)');v.addColorStop(.65,'rgba(150,225,255,.25)');v.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=v;g.fillRect(0,0,76,107);g.restore()}}g.restore()};
  const line=(s,y,z,al=1,ink='#FFF9EC')=>{g.save();g.globalAlpha=al;g.fillStyle=ink;s.split('\n').forEach((q,i)=>say(q,w/2,y+i*z*1.35,z,600,'center'));g.restore()};
  // three pulls with a breath between them, like a careful hand
  const pull=u=>{let v=0;for(const[a,b,d]of[[0,.3,.3],[.4,.62,.3],[.74,1,.4]])v+=d*smooth(lim((u-a)/(b-a)));return v};
  const U0=Math.min(w/100,h*.0056),draw=T=>onto(c,w,h,U0,()=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;draw.T=T;
   if(T<REEL.open){const u=lim((T-REEL.tear)/(REEL.open-.02-REEL.tear));cut=T>REEL.tear?Math.max(.001,pull(u)):.0005;cutDir=1;quick=openT=0;const d=cut-(draw.c||0);if(S&&T>REEL.tear&&d>.0004)S.d.rip(d,cut,S.c.currentTime+.005);draw.c=cut;SC.tease.paint(2.15+T*(T<1.5?1.05:1),-1);line(PG.find(p=>p.page==='tease')?.line||'',h*.125,h*.036,smooth(T/.5));return}
   const o=T-REEL.open,y=cardY(),x=w/2;
   if(T<REEL.over){cut=1;cutDir=1;intro=true;SC.aura.draw(o);
    const q=SC.tease.cam(9),up=spring(Math.max(0,o-.22)*.72),fall=o>.62?Math.pow((o-.62)/.6,2)*H*.75:0,m=q.y+fall,hw=q.w/2,f=lim((o-1.4)/.85),e=1-Math.pow(1-f,3),lift=Math.sin(f*Math.PI),ch=U*107*CS;
    g.save();if(o<1.35&&m<H*1.2){g.beginPath();g.moveTo(-w,-h);g.lineTo(w*2,-h);for(let i=0;i<=20;i++){const v=1-i/10;g.lineTo(x+hw*v,m+hw*(.1+.135*(1-v*v)))}g.closePath();g.clip()}
    card(x,y+(1-up)*(q.y+U*8-(y-ch/2)),U*CS*(lerp(.84,1,smooth(f*1.3))+lift*.07),180*(1-e),Math.sin(o*1.5)*.8*lim(o-2),Math.sin(o*1.1)*.5*lim(o-2),0,(o-2.3)/1.1);g.restore();
    if(o>2.3)line(PG.find(p=>p.page==='aura')?.before||'',h*.078,h*.026,smooth((o-2.3)/.4),INK);return}
   const v=T-REEL.over,m=smooth(v/.75),Q=w/1080;g.save();g.scale(Q,Q);overview(v,()=>{});g.restore();U=U0;card(lerp(x,382*Q,m),lerp(y,694*Q,m),lerp(U*CS,8.05*Q,m),0,Math.sin(T*1.3)*.7,Math.sin(T*.9)*.4,-.03*m,((v-1.2)%4.6)/1.1)});
  draw(0);const st=c.captureStream(30);if(S)S.tape.stream.getAudioTracks().forEach(t=>st.addTrack(t));rec=new MediaRecorder(st,{mimeType:type,videoBitsPerSecond:7e6,audioBitsPerSecond:16e4});const bits=[];rec.ondataavailable=e=>e.data.size&&bits.push(e.data);const done=new Promise(r=>rec.onstop=r);rec.start(1000);
  const T1=now(),said={};if(S){const t=S.c.currentTime;S.d.run(t+.03);S.d.scene('tease',t,.2)}
  const once=(k,f)=>{if(S&&!said[k]){said[k]=1;f(S.c.currentTime)}};
  await new Promise(r=>{const step=()=>{const T=now()-T1;if(stop||T>=REEL.end){r();return}const q0=performance.now();draw(T);frame_++;film.ms=(film.ms||0)+performance.now()-q0;
    if(T>=REEL.open)once('open',t=>{S.d.tear(t);S.d.scene('torn',t,.1);S.d.flip(t+1.62);if(!D.music)S.d.run(t+1.62)});if(T>=REEL.open+1.58)once('aura',t=>S.d.scene('aura',t,.05));if(T>=REEL.over)once('over',t=>S.d.scene('summary',t,.6));if(T>=REEL.end-1.1)once('out',t=>S.to.gain.setTargetAtTime(0,t,.32));
    if(!(frame_%15))p.textContent=W.filming.replace('{n}',Math.ceil(REEL.end-T));requestAnimationFrame(step)};step()});
  rec.stop();await done;if(stop)return;film.frames=frame_;
  const ext=type.includes('mp4')?'mp4':'webm',data=new Blob(bits,{type:'video/'+ext}),el=document.createElement('video');Object.assign(el,{controls:true,playsInline:true,loop:true,src:shown=URL.createObjectURL(data)});cancelFilm=null;sheet(el,W.filmed,{filename:'my-aura.'+ext,data});el.play().catch(()=>{})
 }finally{if(rec&&rec.state!=='inactive')rec.stop();S?.end();reel=false;cancelFilm=null;[cut,cutDir,quick,openT,intro]=o0;document.removeEventListener('visibilitychange',away);kick()}}
