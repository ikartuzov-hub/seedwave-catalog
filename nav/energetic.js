/* SeedWave · Живой Энергетик — общий файл (v1, 11.12.2026).
   Шар с орбитами и точками, заряд, шоу зарядки и сигналы «Тёплая звезда». Вынесено из Treino /demo/live/ без изменения поведения.
   Рисует и звучит сам телефон: ни файлов, ни сети, ни платных вызовов.

   Подключение — одна строка:  <script src="https://seedwave.pt/nav/energetic.js"></script>
   Запуск:  const en = SWEnergetic.mount(canvas, { charge: 1, sound: "on", vars: ["--me","--them"], ink: "--ink" });

   Команды:
     en.state("idle" | "listen" | "think" | "speak")   состояние (без аргумента — вернуть текущее)
     en.level(v)  ·  en.pulse(v)                       уровень звука 0..1: задать / подтолкнуть вверх
     en.side(0..1)                                     чей голос: 0 — первый цвет, 1 — второй (плавный переток)
     en.charge(v, now)                                 заряд 0..1: 3 орбиты → 2 → 1 → только ядро; now=true — без плавности
     en.rings()                                        сколько орбит видно сейчас (0–3)
     en.show(to, cb)  ·  en.showing()                  шоу зарядки до уровня to, затем cb
     en.sfx("wake" | "turn" | "saved" | "low" | "charge")   сигнал
     en.sound("on" | "loud" | "off")                   режим звука (без аргумента — вернуть текущий)
     en.colors("#B8742E", "#0B7480")                   цвета проекта; en.colors() — снова брать из CSS-переменных страницы
     en.analyser(node)                                 настоящая громкость микрофона (AnalyserNode), если есть
     en.onFrame = fn(en)                               вызов на каждом кадре (например, показать кнопку «?»)
     en.reduce                                         у человека включено «уменьшить движение»
     en.destroy()                                      остановить
*/
(function(){
"use strict";
const hex=c=>{c=c.replace("#","");return [0,2,4].map(i=>parseInt(c.slice(i,i+2),16));};
const mix=(a,b,k)=>a.map((v,i)=>Math.round(v+(b[i]-v)*k));
const ORB=[1.22,1.52,1.82];

function mount(cv,o){
  o=o||{};
  const root=document.documentElement, cx=cv.getContext("2d");
  const vars=o.vars||["--me","--them"], inkVar=o.ink||"--ink";
  const isDark=o.dark||(()=>root.dataset.theme==="dark");
  const reduce=matchMedia("(prefers-reduced-motion:reduce)").matches;
  const css=n=>getComputedStyle(root).getPropertyValue(n).trim();
  let fixed=null, W=0,H=0, st="idle", level=0, target=0, hue=0, hueT=0, tm=0, alive=true;
  let E=typeof o.charge==="number"?o.charge:1, Et=E, spin=1, show=0, burst=0, showing=false;
  let analyser=null, buf=null, ac=null, snd=o.sound||"on";

  function size(){const d=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0);}
  const ro=new ResizeObserver(size); ro.observe(cv); size();
  const P=Array.from({length:180},(_,i)=>{const k=i%3;return {o:k,a:Math.random()*6.283,r:ORB[k]+Math.random()*.12,s:(.003+Math.random()*.006)*(k%2?-1:1),z:Math.random(),c:Math.random()};});
  const rings=()=>E>.66?3:E>.33?2:E>.12?1:0;

  function draw(){
    if(!alive) return;
    tm+=1/60; level+=(target-level)*.2; hue+=(hueT-hue)*.06; if(!showing) E+=(Et-E)*.03;
    if(st==="listen"&&!analyser) target*=.93;           // без анализатора уровень гаснет между словами
    if(analyser){analyser.getByteTimeDomainData(buf);let s=0;for(const v of buf){const x=(v-128)/128;s+=x*x;} const rms=Math.sqrt(s/buf.length); if(st==="listen") target=Math.min(1,rms*5);}
    const dark=isDark(), cMe=fixed?fixed[0]:hex(css(vars[0])), cTh=fixed?fixed[1]:hex(css(vars[1])), col=mix(cMe,cTh,hue), ink=hex(css(inkVar)||"#14232A");
    cx.clearRect(0,0,W,H);
    const X=W/2,Y=H/2,base=Math.min(W,H)*.2,breath=reduce?0:Math.sin(tm*1.3)*.04;
    const amp=st==="idle"?.03:st==="think"?.07:.05+level*.32;
    cx.globalCompositeOperation=dark?"lighter":"source-over";
    const g=cx.createRadialGradient(X,Y,base*.2,X,Y,base*2.6+level*base*1.4);
    g.addColorStop(0,`rgba(${col},${(dark?.35:.22)*(.45+.55*E)})`);g.addColorStop(1,`rgba(${col},0)`);cx.fillStyle=g;cx.fillRect(0,0,W,H);
    for(let k=0;k<4;k++){const R=base*(1+breath+k*.06),ph=tm*(st==="think"?2.6:1.1)*(k%2?-1:1)+k*1.7;cx.beginPath();
      for(let i=0;i<=72;i++){const a=i/72*6.283,n=Math.sin(a*3+ph)*.5+Math.sin(a*5-ph*1.3+k)*.3+Math.sin(a*2+ph*.7)*.2,r=R*(1+n*amp*(1+k*.25));i?cx.lineTo(X+Math.cos(a)*r,Y+Math.sin(a)*r):cx.moveTo(X+Math.cos(a)*r,Y+Math.sin(a)*r);}
      cx.closePath();const lg=cx.createRadialGradient(X-R*.3,Y-R*.35,R*.1,X,Y,R*1.2),al=dark?.22-.04*k:.18-.03*k;
      lg.addColorStop(0,`rgba(255,255,255,${dark?.18:.55})`);lg.addColorStop(.45,`rgba(${col},${al+.1})`);lg.addColorStop(1,`rgba(${col},${al*.4})`);cx.fillStyle=lg;cx.fill();}
    // заряд: число орбит и точек = запас (3 → 2 → 1 → только ядро)
    const rn=rings(),n=Math.round(P.length*Math.max(.08,E)),act=st==="idle"?.55:1;
    for(let k=0;k<rn;k++){cx.strokeStyle=`rgba(${col},${(dark?.18:.14)*Math.min(1,E*1.5)})`;cx.lineWidth=1;cx.beginPath();cx.ellipse(X,Y,base*ORB[k]*(1+level*.25),base*ORB[k]*.92*(1+level*.25),0,0,6.283);cx.stroke();}
    for(let i=0;i<n;i++){const p=P[i];if(p.o>=rn)continue;p.a+=p.s*spin*(st==="think"?4:1)*(reduce?.4:1);
      const rr=base*(p.r+level*.5*p.z)*(1+burst*(.25+p.z*.9)),px=X+Math.cos(p.a)*rr,py=Y+Math.sin(p.a)*rr*.92;
      const pc=show>0?mix(mix(cMe,cTh,(Math.sin(tm*6+p.c*6.283)+1)/2),[255,214,120],show*.5):col;
      cx.fillStyle=`rgba(${dark?pc:mix(pc,ink,.2)},${(.3+.55*p.z)*act})`;cx.beginPath();cx.arc(px,py,1+p.z*1.8+level*2*p.z+show*2*p.z,0,6.283);cx.fill();}
    if(show>0){const fl=cx.createRadialGradient(X,Y,0,X,Y,base*3);fl.addColorStop(0,`rgba(255,230,160,${show*.35})`);fl.addColorStop(1,"rgba(255,230,160,0)");cx.fillStyle=fl;cx.fillRect(0,0,W,H);}
    cx.globalCompositeOperation="source-over";
    cx.fillStyle=`rgba(255,255,255,${dark?.55:.8})`;cx.beginPath();cx.arc(X-base*.22,Y-base*.28,base*.12*(1+level*.6),0,6.283);cx.fill();
    if(en.onFrame){ try{en.onFrame(en);}catch(e){} }
    requestAnimationFrame(draw);
  }

  /* Шоу зарядки: вспышка из ядра, три орбиты раскручиваются, ~180 точек разлетаются и собираются, заряд растёт до to.
     «Уменьшить движение» — короткий мягкий наплыв без вращения и вспышки. */
  function chargeShow(to,cb){ const dur=reduce?900:3400,e0=Math.min(E,.12),t0=performance.now(); showing=true; st="think"; sfx("charge");
    (function f(){ const k=Math.min(1,(performance.now()-t0)/dur),sn=Math.sin(Math.PI*k); E=e0+(to-e0)*(1-Math.pow(1-k,3));
      if(!reduce){ spin=1+9*sn; show=sn; target=.6*sn; burst=Math.sin(Math.PI*Math.min(1,k*1.6))*.9; }
      if(k<1) requestAnimationFrame(f); else { spin=1;show=0;burst=0;target=0;st="idle";showing=false;Et=E; cb&&cb(); } })(); }

  /* Сигналы «Тёплая звезда» (выбор Игоря 11.12.2026): мягкий «хор» из трёх чуть расстроенных тонов + долгое эхо.
     Синтез Web Audio, без файлов, тише речи. Режим: обычный · громче (для старших) · без звука. */
  function sbus(){ const out=ac.createGain(), lp=ac.createBiquadFilter(), d=ac.createDelay(1.5), g=ac.createGain(), w=ac.createGain(); lp.type="lowpass"; lp.frequency.value=2600;
    d.delayTime.value=.31; g.gain.value=.38; w.gain.value=.34; out.connect(lp); lp.connect(ac.destination); lp.connect(d); d.connect(g); g.connect(d); d.connect(w); w.connect(ac.destination); return out; }
  function tone(b,f,t0,dur,vol,attack,from){ const g=ac.createGain(); g.gain.setValueAtTime(.0001,t0); g.gain.linearRampToValueAtTime(vol*(snd==="loud"?1.9:1),t0+attack); g.gain.exponentialRampToValueAtTime(.0001,t0+dur); g.connect(b);
    for(const det of [0,-7,7]){ const os=ac.createOscillator(); os.detune.value=det; if(from){ os.frequency.setValueAtTime(from,t0); os.frequency.exponentialRampToValueAtTime(f,t0+.9); } else os.frequency.value=f; os.connect(g); os.start(t0); os.stop(t0+dur+.1); } }
  function sfx(n){ if(snd==="off") return; try{ if(!ac){ const A=window.AudioContext||window.webkitAudioContext; if(!A) return; ac=new A(); }
    const go=()=>{ const b=sbus(), t0=ac.currentTime+.03, loud=snd==="loud";
      if(n==="wake"){ tone(b,293.7,t0,.7,.07,.06); tone(b,440,t0+.22,.9,.07,.06); }                                  // проснулся — две ноты вверх
      else if(n==="turn"){ tone(b,loud?392:659.3,t0,loud?.35:.22,loud?.09:.06,.01); }                                 // твоя очередь — для старших громче и ниже
      else if(n==="saved"){ [293.7,370,440].forEach((f,i)=>tone(b,f,t0+i*.05,1.1,.05,.05)); }                         // сохранено — мягкий аккорд
      else if(n==="low"){ tone(b,146.8,t0,1.2,.09,.12,174.6); }                                                       // заряд на исходе — одна низкая нота, чуть оседает
      else if(n==="charge"){ [146.8,220,293.7,370,440,587.3,740,880].forEach((f,i)=>tone(b,f,t0+i*(reduce?.1:.36),1.3,.045,.08)); } };  // шоу зарядки — восходящий перелив
    ac.state==="running" ? go() : ac.resume().then(go).catch(()=>{}); }catch(e){} }

  const en={
    reduce:reduce, onFrame:null,
    state:s=>{ if(s===undefined) return st; st=s; return en; },
    level:v=>{ if(v===undefined) return level; target=v; return en; },
    pulse:v=>{ target=Math.max(target,v); return en; },
    side:k=>{ hueT=k; return en; },
    charge:(v,now)=>{ if(v===undefined) return E; Et=v; if(now) E=v; return en; },
    rings:rings,
    show:chargeShow, showing:()=>showing,
    sfx:sfx,
    sound:m=>{ if(m===undefined) return snd; snd=m; return en; },
    colors:(a,b)=>{ fixed=a&&b?[hex(a),hex(b)]:null; return en; },
    analyser:node=>{ analyser=node||null; buf=node?new Uint8Array(node.fftSize):null; return en; },
    destroy:()=>{ alive=false; ro.disconnect(); }
  };
  requestAnimationFrame(draw);
  return en;
}
window.SWEnergetic={mount:mount,v:1};
})();
