{
const {cards:CARDS,vf:VF,glossary:GL,trous_keywords:KW,map_links:ADJ,frises:FR,fec_steps:FS,meiose_steps:MEI,cycle_curves:CC,order:ORDER,fiches:FICHES,themes:THEMES}=DATA;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const norm=s=>(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/[’']/g,"'").trim();
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const mmss=s=>String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');
const isDark=()=>document.documentElement.dataset.theme==='dark'||(!document.documentElement.dataset.theme&&matchMedia('(prefers-color-scheme: dark)').matches);

/* ---------- routeur ---------- */
const views=$$('.view');
let current='';
const show=()=>{
  const raw=decodeURIComponent((location.hash||'#accueil').slice(1));
  let target=document.getElementById(raw), id=raw;
  if(target&&!target.classList.contains('view')){const v=target.closest('.view');id=v?v.id:'accueil'}
  else if(!target)id='accueil';
  const changed=id!==current;current=id;
  views.forEach(v=>v.hidden=v.id!==id);
  $$('[data-nav]').forEach(a=>{const on=a.dataset.nav===id;a.classList.toggle('on',on);if(on)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
  $$('.tabbar [data-tab]').forEach(t=>t.classList.toggle('on',t.dataset.tab===id||(t.dataset.tab==='fiche'&&/^f\d$/.test(id))));
  if(target&&target.id!==id){requestAnimationFrame(()=>{target.scrollIntoView({block:'start'});target.classList.remove('flash');void target.offsetWidth;target.classList.add('flash')})}
  else if(changed)window.scrollTo(0,0);
  if(id==='cartes')fcRender();
  if(id==='vraifaux'&&!vfState.order)vfStart();
  if(id==='qcm')qcmEnter();else qcmLeave();
  if(id==='f4')drawCycle();
  if(id==='f1')drawMei();
  if(id==='accueil')paintHome();
  const f=FICHES.find(x=>'f'+x.n===id);
  document.title=f?`Fiche ${f.n} · ${f.title} · Résumé SVT DS1`:id==='qcm'?'QCM du bac · Résumé SVT DS1':'Résumé SVT DS1';
};
window.addEventListener('hashchange',show);

/* ---------- thème ---------- */
const TH=['auto','light','dark'],THL={auto:'Auto',light:'Clair',dark:'Sombre'};
let theme=store.get('svt-theme')||'auto';
const applyTheme=()=>{if(theme==='auto')delete document.documentElement.dataset.theme;else document.documentElement.dataset.theme=theme;$('#themeTxt').textContent=THL[theme];$('#themeBtn').setAttribute('aria-label','Thème : '+THL[theme]+' (changer)')};
$('#themeBtn').addEventListener('click',()=>{theme=TH[(TH.indexOf(theme)+1)%3];store.set('svt-theme',theme);applyTheme()});
applyTheme();

/* ---------- progression ---------- */
const done=new Set((store.get('svt-done')||'').split(',').filter(Boolean));
let revoir=new Set((store.get('svt-revoir')||'').split(',').filter(Boolean).map(Number));
let qErr=new Set((store.get('svt-qcm-err')||'').split(',').filter(Boolean).map(Number));
const paint=()=>{
  $$('[data-ok]').forEach(i=>{const on=done.has(i.dataset.ok);i.classList.toggle('on',on);if(i.classList.contains('okt'))i.textContent=on?'✓ maîtrisée':''});
  $$('.done input').forEach(b=>b.checked=done.has(b.dataset.f));
  $$('[data-progtxt]').forEach(e=>e.textContent=done.size+' / 9');
  $$('[data-progbar]').forEach(e=>e.style.width=(done.size/9*100)+'%');
  $$('[data-errcount]').forEach(e=>{e.textContent=qErr.size;e.hidden=!qErr.size});
  $$('[data-errcount-n]').forEach(e=>e.textContent=qErr.size);
  $('#revoirN').textContent=revoir.size;
};
$$('.done input').forEach(b=>b.addEventListener('change',()=>{b.checked?done.add(b.dataset.f):done.delete(b.dataset.f);store.set('svt-done',[...done].join(','));paint()}));
function paintHome(){
  paint();
  const n=ORDER.find(k=>!done.has(String(k)));const a=$('#nextFiche');
  if(n){const f=FICHES.find(x=>x.n===n);a.className='next c'+n;a.href='#f'+n;a.innerHTML=`<span class="num">${String(n).padStart(2,'0')}</span><span><small>Prochaine fiche à réviser</small><b>${esc(f.title)}</b><small>≈ ${f.minutes} min</small></span>`}
  else{a.className='next cq';a.href='#qcm';a.innerHTML=`<span class="num">✓</span><span><small>Les 9 fiches sont maîtrisées</small><b>Passe aux QCM du bac</b><small>${qErr.size?qErr.size+' erreurs à revoir':'Tout le programme'}</small></span>`}
}

/* ---------- mode révision (flou) ---------- */
const revBtn=$('#revBtn');
const setRev=on=>{document.body.classList.toggle('revise',on);revBtn.setAttribute('aria-pressed',on);$$('.rv.shown').forEach(e=>e.classList.remove('shown'));store.set('svt-rev',on?'1':'0')};
revBtn.addEventListener('click',()=>setRev(!document.body.classList.contains('revise')));
setRev(store.get('svt-rev')==='1');
document.addEventListener('click',e=>{const r=e.target.closest('.rv');if(r&&document.body.classList.contains('revise')&&!e.target.closest('input'))r.classList.toggle('shown')});

/* ---------- carte : surbrillance + agrandir ---------- */
const msvg=$('#sheet svg');
$$('#sheet a.node').forEach(n=>{
  const on=()=>{msvg.classList.add('hl');const k=n.dataset.k;$$('#sheet a.node').forEach(m=>{m.classList.toggle('on',m===n||(ADJ[k]||[]).includes(m.dataset.k));m.classList.toggle('me',m===n)})};
  const off=()=>msvg.classList.remove('hl');
  n.addEventListener('mouseenter',on);n.addEventListener('focus',on);n.addEventListener('mouseleave',off);n.addEventListener('blur',off);
});
const sheet=$('#sheet'),bigBtn=$('#bigBtn');
bigBtn.addEventListener('click',()=>{const b=sheet.classList.toggle('big');bigBtn.textContent=b?'Fermer':'Agrandir'});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&sheet.classList.contains('big'))bigBtn.click()});
sheet.addEventListener('click',e=>{if(e.target.closest('a.node')&&sheet.classList.contains('big'))bigBtn.click()});

/* ---------- glossaire au survol ---------- */
const terms=Object.keys(GL).sort((a,b)=>b.length-a.length);
$$('.fiche').forEach(sec=>{
  const used=new Set();
  const walker=document.createTreeWalker(sec.querySelector('.fbody'),NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement.closest('.bac,svg,th,h2,h3,.legend,a,.g,.widget,.frise,button,.t,summary,figcaption')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT});
  const nodes=[];while(walker.nextNode())nodes.push(walker.currentNode);
  nodes.forEach(node=>{
    for(const t of terms){
      if(used.has(t)||!node)continue;
      const i=node.nodeValue.indexOf(t);if(i<0)continue;
      used.add(t);
      const after=node.splitText(i);after.splitText(t.length);
      const sp=document.createElement('span');sp.className='g';sp.tabIndex=0;sp.dataset.d=GL[t];sp.textContent=t;
      after.replaceWith(sp);node=sp.nextSibling;if(!node)break;
    }
  });
});

/* ---------- rédactions à trous ---------- */
$$('.trous-btn').forEach(btn=>{
  const bacEl=btn.closest('.bac');const ps=[...bacEl.querySelectorAll('p')];
  btn.addEventListener('click',()=>{
    if(bacEl.classList.toggle('holes')){
      ps.forEach(p=>{p.dataset.o=p.innerHTML;let h=p.innerHTML,c=0;
        for(const k of KW){if(c>=9)break;const re=new RegExp('(^|[^\\wÀ-ÿ])('+k.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')(?=[^\\wÀ-ÿ]|$)');
          if(re.test(h)&&!h.includes('data-a="'+k+'"')){h=h.replace(re,(m,a,b)=>a+'<input data-a="'+esc(b)+'" size="'+Math.max(4,b.length)+'" aria-label="mot manquant" autocomplete="off" autocapitalize="off" spellcheck="false">');c++}}
        p.innerHTML=h;p.classList.remove('rv')});
      btn.textContent='Texte complet';
      const chk=document.createElement('button');chk.type='button';chk.className='chk';chk.textContent='Vérifier';btn.after(chk);
      chk.addEventListener('click',()=>{let ok=0,all=0;bacEl.querySelectorAll('input').forEach(i=>{all++;const g=norm(i.value)===norm(i.dataset.a);i.classList.toggle('ok',g);i.classList.toggle('ko',!g);if(g)ok++;else{i.placeholder=i.dataset.a;if(i.value)i.title='Réponse : '+i.dataset.a}});chk.textContent='Vérifier · '+ok+' / '+all});
      bacEl.querySelector('input')?.focus();
    }else{ps.forEach(p=>{p.innerHTML=p.dataset.o;p.classList.add('rv')});btn.textContent='À trous';bacEl.querySelector('.chk')?.remove()}
  });
});

/* ---------- légendes en quiz ---------- */
$$('#f8 .legend').forEach(lg=>{
  const h=lg.closest('.fl,.two>div')?.querySelector('h3');if(!h)return;
  const b=document.createElement('button');b.type='button';b.className='lq';b.textContent='Quiz';h.append(b);
  const sub=document.createElement('button');sub.type='button';sub.className='lq';sub.textContent='Vérifier';sub.hidden=true;h.append(sub);
  const sc=document.createElement('span');sc.className='lscore';h.append(sc);
  let on=false;
  b.addEventListener('click',()=>{
    on=!on;sc.textContent='';sub.hidden=!on;b.textContent=on?'Afficher les noms':'Quiz';
    lg.querySelectorAll(':scope>div').forEach(d=>{const s=d.querySelector('span');
      if(on){s.hidden=true;const i=document.createElement('input');i.setAttribute('aria-label','Légende '+d.querySelector('b').textContent);i.autocomplete='off';i.spellcheck=false;i.dataset.a=s.dataset.a;d.append(i)}
      else{s.hidden=false;d.querySelector('input')?.remove()}});
    if(on)lg.querySelector('input')?.focus();
  });
  lg.addEventListener('keydown',e=>{if(e.key==='Enter'){const ins=[...lg.querySelectorAll('input')];const k=ins.indexOf(e.target);if(ins[k+1])ins[k+1].focus();else sub.click()}});
  sub.addEventListener('click',()=>{let ok=0,all=0;lg.querySelectorAll('input').forEach(i=>{all++;const a=norm(i.value),r=norm(i.dataset.a);const key=r.split(/[ (:,·]/).find(w=>w.length>3)||r;const g=a.length>2&&(r.includes(a)||a.includes(key));i.classList.toggle('ok',g);i.classList.toggle('ko',!g);if(g)ok++;else i.placeholder=i.dataset.a});sc.textContent=ok+' / '+all});
});

/* ---------- curseur du cycle (fiche 4) ---------- */
const lerp=(pts,d)=>{for(let i=0;i<pts.length-1;i++){const[a,va]=pts[i],[b,vb]=pts[i+1];if(d>=a&&d<=b)return va+(vb-va)*(d-a)/(b-a)}return pts[pts.length-1][1]};
const {LH,FSH,E2,P}=CC;
const endo=d=>d<=5?7-6*(d-1)/4:d<=14?1+2*(d-5)/9:d<=21?3+4*(d-14)/7:7;
const cyc=$('#w-cycle');let day=+(store.get('svt-day')||14),playT=null;
if(!(day>=1&&day<=28))day=14;
if(cyc){cyc.innerHTML=`<h3>Le cycle en direct</h3><p class="wsub">Fais glisser le jour : ovaire, hormones, rétrocontrôle et utérus changent ensemble.</p>
<div class="ctl"><span class="day" id="cDay">J14</span><input type="range" id="cR" min="1" max="28" step="1" aria-label="Jour du cycle"><button type="button" id="cPlay">Lecture</button><button type="button" data-j="3">Règles</button><button type="button" data-j="13">Pic de LH</button><button type="button" data-j="21">Corps jaune</button></div>
<div class="cyc"><div class="fig" id="cFig"><svg role="img" aria-label="Courbes hormonales du cycle"></svg></div><dl class="facts" id="cFacts"></dl></div>
<div class="mini"><span class="small">Endomètre</span><div class="endo"><i id="cEndo"></i></div></div>`;
  const r=$('#cR');r.value=day;
  r.addEventListener('input',()=>{day=+r.value;store.set('svt-day',day);drawCycle()});
  cyc.querySelectorAll('[data-j]').forEach(b=>b.addEventListener('click',()=>{day=+b.dataset.j;r.value=day;store.set('svt-day',day);drawCycle()}));
  $('#cPlay').addEventListener('click',e=>{if(playT){clearInterval(playT);playT=null;e.target.textContent='Lecture';return}e.target.textContent='Pause';playT=setInterval(()=>{if($('#f4').hidden){clearInterval(playT);playT=null;$('#cPlay').textContent='Lecture';return}day=day%28+1;r.value=day;drawCycle()},450)});
  new ResizeObserver(()=>drawCycle()).observe($('#cFig'));
}
function drawCycle(){
  const f=$('#cFig');if(!f||!f.clientWidth)return;const s=f.querySelector('svg');const W=f.clientWidth,H=f.clientHeight;
  const L=46,Rr=W<520?54:84,T=22,Bm=34,ph=(H-T-Bm-44)/2;
  const X=d=>L+(d-1)/27*(W-L-Rr);
  const line=(pts,mx,y0,col,dash)=>{let p='';for(let d=1;d<=28;d+=.25)p+=(p?'L':'M')+X(d).toFixed(1)+','+(y0+ph-lerp(pts,d)/mx*ph).toFixed(1);return `<path d="${p}" fill="none" stroke="${col}" stroke-width="${dash?2:2.8}" ${dash?'stroke-dasharray="6 4"':''}/>`};
  const y1=T,y2=T+ph+44;
  let o=`<text x="${L}" y="${y1-6}" font-size="12" font-weight="600" fill="#3a3a36">HYPOPHYSE</text><text x="${L}" y="${y2-6}" font-size="12" font-weight="600" fill="#3a3a36">OVAIRE</text>`;
  o+=`<line x1="${L}" y1="${y1+ph}" x2="${W-Rr}" y2="${y1+ph}" stroke="#bbb"/><line x1="${L}" y1="${y2+ph}" x2="${W-Rr}" y2="${y2+ph}" stroke="#bbb"/>`;
  o+=line(LH,27,y1,'#2c5d8f')+line(FSH,27,y1,'#2c5d8f',1)+line(E2,260,y2,'#b0662a')+line(P,16,y2,'#b0662a',1);
  const sep=(a,b,g)=>{let ya=a,yb=b;if(Math.abs(ya-yb)<g){const m=(ya+yb)/2;ya=m-g/2;yb=m+g/2}return[ya,yb]};
  const [yL,yF]=sep(y1+ph-lerp(LH,28)/27*ph-2,y1+ph-lerp(FSH,28)/27*ph+4,15);
  const [yE,yP]=sep(y2+ph-lerp(E2,28)/260*ph-2,y2+ph-lerp(P,28)/16*ph+4,15);
  o+=`<text x="${W-Rr+8}" y="${yL}" font-size="12" fill="#2c5d8f" font-weight="700" dominant-baseline="middle">LH</text><text x="${W-Rr+8}" y="${yF}" font-size="12" fill="#2c5d8f" dominant-baseline="middle">FSH</text><text x="${W-Rr+8}" y="${yE}" font-size="12" fill="#b0662a" font-weight="700" dominant-baseline="middle">E2</text><text x="${W-Rr+8}" y="${yP}" font-size="12" fill="#b0662a" dominant-baseline="middle">P</text>`;
  [1,7,14,21,28].forEach(d=>o+=`<text x="${X(d)}" y="${H-12}" font-size="12" text-anchor="middle" fill="#3a3a36">J${d}</text>`);
  o+=`<line x1="${X(day)}" y1="${y1}" x2="${X(day)}" y2="${y1+ph+6}" stroke="#000" stroke-width="1.5"/><line x1="${X(day)}" y1="${y2}" x2="${X(day)}" y2="${y2+ph+6}" stroke="#000" stroke-width="1.5"/><circle cx="${X(day)}" cy="${y1+ph-lerp(LH,day)/27*ph}" r="5" fill="#2c5d8f"/><circle cx="${X(day)}" cy="${y2+ph-lerp(E2,day)/260*ph}" r="5" fill="#b0662a"/><circle cx="${X(day)}" cy="${y2+ph-lerp(P,day)/16*ph}" r="4" fill="#fff" stroke="#b0662a" stroke-width="2"/>`;
  s.innerHTML=o;
  const d=day;
  const phase=d<=5?'Menstruelle (début de la phase folliculaire)':d<14?'Folliculaire':d===14?'Ovulation':'Lutéale';
  const ova=d<=5?'≈ 10 follicules tertiaires recrutés':d<=11?'Un follicule dominant grossit ; les autres s’atrésient':d<=13?'Follicule mûr de De Graaf ; la DR s’achève → ovocyte II':d===14?'Rupture du follicule : expulsion de l’ovocyte II':d<=26?'Corps jaune'+(d>=20&&d<=22?' (maximal)':''):'Le corps jaune régresse';
  const rc=d<=5?['Levée du RC : FSH ↑','#2c5d8f']:d<=11?['RC (−) : FSH ↓','#b0662a']:d<=13?['RC (+) : pic de LH','#c4161c']:d===14?['Pic de LH → ovulation','#c4161c']:d<=26?['RC (−) E2 + P ; P bloque le RC (+)','#b0662a']:['Levée du RC : FSH ↑','#2c5d8f'];
  const ute=d<=5?'Règles : destruction des 2/3, couche basale conservée':d<=14?'Régénération, glandes en tubes droites':d<=26?'Dentelle utérine, silence utérin':'Nécrose → règles à J1';
  $('#cDay').textContent='J'+d;
  $('#cFacts').innerHTML=[['Phase',phase],['Ovaire',ova],['Hormones','E2 ≈ '+Math.round(lerp(E2,d))+' pg·mL⁻¹ · P ≈ '+lerp(P,d).toFixed(1)+' ng·mL⁻¹ · LH ≈ '+Math.round(lerp(LH,d))+' ng·mL⁻¹'],['Rétrocontrôle',`<span class="rc" style="border-color:${rc[1]}">${rc[0]}</span>`],['Utérus',ute+' · ≈ '+endo(d).toFixed(1)+' mm'],['Glaire',d>=11&&d<=15?'Filante, perméable':'Dense, imperméable'],['Température',d<=14?'< 37 °C':'> 37 °C (effet de P)']].map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('');
  $('#cEndo').style.width=(endo(d)/7*100)+'%';
}

/* ---------- méiose pas à pas (fiche 1) ---------- */
let meiSex='m',meiStep=0;
const mw=$('#w-meiose');
if(mw){mw.innerHTML=`<h3>La méiose pas à pas</h3><p class="wsub">Deux paires d’homologues suffisent pour voir le principe (bleu : paternel, rouge : maternel).</p>
<div class="ctl"><button type="button" id="mM" aria-pressed="true">Lignée mâle</button><button type="button" id="mF" aria-pressed="false">Lignée femelle</button></div>
<div class="steps ctl" id="mSteps"></div><div class="mei"><div class="fig" id="mFig" style="min-height:260px"><svg role="img" aria-label="Schéma de la cellule"></svg></div><div><dl class="facts" id="mFacts"></dl><p class="stepTxt" id="mTxt"></p></div></div>`;
  const setSex=s=>{meiSex=s;meiStep=0;$('#mM').setAttribute('aria-pressed',s==='m');$('#mF').setAttribute('aria-pressed',s==='f');drawMei()};
  $('#mM').addEventListener('click',()=>setSex('m'));$('#mF').addEventListener('click',()=>setSex('f'));
  new ResizeObserver(()=>drawMei()).observe($('#mFig'));
}
function chromo(x,y,h,col,dbl){const c=`stroke="${col}" stroke-width="5" stroke-linecap="round"`;return dbl?`<line x1="${x-4}" y1="${y-h/2}" x2="${x-4}" y2="${y+h/2}" ${c}/><line x1="${x+4}" y1="${y-h/2}" x2="${x+4}" y2="${y+h/2}" ${c}/><circle cx="${x}" cy="${y}" r="4" fill="${col}"/>`:`<line x1="${x}" y1="${y-h/2}" x2="${x}" y2="${y+h/2}" ${c}/>`}
function drawMei(){
  const f=$('#mFig');if(!f||!f.clientWidth)return;const W=f.clientWidth,H=f.clientHeight;const steps=MEI[meiSex];const st=steps[meiStep];
  $('#mSteps').innerHTML=steps.map((s,i)=>`<button type="button" data-i="${i}" class="${i===meiStep?'pri':''}" aria-pressed="${i===meiStep}">${i+1}. ${s[0]}</button>`).join('')+`<button type="button" id="mNext">Étape suivante →</button>`;
  $$('#mSteps [data-i]').forEach(b=>b.addEventListener('click',()=>{meiStep=+b.dataset.i;drawMei()}));
  $('#mNext').addEventListener('click',()=>{meiStep=(meiStep+1)%steps.length;drawMei();$('#mNext').focus()});
  const kind=st[4],n=st[3];const B='#2c5d8f',Rd='#c4161c';
  let o='';const gap=10,cw=Math.min(150,(W-24-gap*(Math.max(n,2)-1))/Math.max(n,2));const big=kind.endsWith('g');
  const cells=big?[{x:W*.34,r:Math.min(86,H*.36,W*.25)},{x:W*.8,r:24}]:Array.from({length:n},(_,i)=>({x:W/2+(i-(n-1)/2)*(cw+gap),r:Math.min(cw/2-2,70)}));
  cells.forEach((c,i)=>{const cy=H/2-14;
    if(kind==='z'){const zx=c.x-Math.min(26,cw/2-16);c.x=zx;o+=`<ellipse cx="${c.x}" cy="${cy}" rx="16" ry="11" fill="#fff" stroke="#000" stroke-width="2"/><path d="M${c.x+16},${cy} q${Math.min(14,cw/7)},-10 ${Math.min(26,cw/3.6)},0 t${Math.min(26,cw/3.6)},0" fill="none" stroke="#000" stroke-width="2"/>`;o+=chromo(c.x-4,cy,10,i%2?Rd:B,0)+chromo(c.x+5,cy,6,i<2?B:Rd,0);return}
    o+=`<circle cx="${c.x}" cy="${cy}" r="${c.r}" fill="#fff" stroke="#000" stroke-width="2"/>`;
    const dbl=kind[0]==='d';const s=c.r/70;
    if(kind.startsWith('s2')||kind.startsWith('d2')){o+=chromo(c.x-26*s,cy,40*s,B,dbl)+chromo(c.x-10*s,cy,40*s,Rd,dbl)+chromo(c.x+10*s,cy,24*s,B,dbl)+chromo(c.x+26*s,cy,24*s,Rd,dbl)}
    else{const a=i%2===0;o+=chromo(c.x-10*s,cy,40*s,a?B:Rd,dbl)+chromo(c.x+12*s,cy,24*s,a?Rd:B,dbl)}
    if(big&&i===1)o+=`<text x="${c.x}" y="${cy+c.r+16}" font-size="12" text-anchor="middle" fill="#3a3a36">globule polaire</text>`;
  });
  o+=`<text x="${W/2}" y="${H-12}" font-size="15" text-anchor="middle" fill="#000" font-weight="700">${esc(st[0])}</text>`;
  f.querySelector('svg').innerHTML=o;
  $('#mFacts').innerHTML=[['Cellule',st[0]],['Chromosomes',st[1].split(':').pop().trim()],['Q d’ADN',st[2]]].map(([a,b])=>`<div><dt>${a}</dt><dd><b>${esc(b)}</b></dd></div>`).join('');
  $('#mTxt').textContent=st[1];
}

/* ---------- fécondation en 8 étapes (fiche 5) ---------- */
let fStep=0;const fw=$('#w-fec');
if(fw){fw.innerHTML=`<h3>La fécondation en 8 images</h3><p class="wsub">Avance étape par étape et dis à voix haute ce qui se passe avant de lire.</p><div class="steps ctl" id="fSteps"></div><div class="mei"><div class="fig" style="min-height:0"><svg viewBox="0 0 460 300" id="fSvg" style="position:static;width:100%;height:auto;display:block" role="img" aria-label="Schéma de la fécondation"></svg></div><div><p class="stepTxt" id="fTxt"></p></div></div>`;drawFec()}
function drawFec(){
  $('#fSteps').innerHTML=FS.map((s,i)=>`<button type="button" data-i="${i}" class="${i===fStep?'pri':''}" aria-pressed="${i===fStep}">${i+1}. ${s[0]}</button>`).join('')+`<button type="button" id="fNext">Suivante →</button>`;
  $$('#fSteps [data-i]').forEach(b=>b.addEventListener('click',()=>{fStep=+b.dataset.i;drawFec()}));
  $('#fNext').addEventListener('click',()=>{fStep=(fStep+1)%FS.length;drawFec();$('#fNext').focus()});
  const k=fStep,cx=250,cy=160;let o='';
  if(k<=2)for(let a=0;a<360;a+=20){const r=112,x=cx+r*Math.cos(a*Math.PI/180),y=cy+r*Math.sin(a*Math.PI/180);o+=`<circle cx="${x}" cy="${y}" r="7" fill="#f3e2ea" stroke="#be185d"/>`}
  o+=`<circle cx="${cx}" cy="${cy}" r="92" fill="none" stroke="#be185d" stroke-width="12" opacity=".3"/><circle cx="${cx}" cy="${cy}" r="78" fill="#fff6f9" stroke="#be185d" stroke-width="2"/>`;
  for(let a=0;a<360;a+=24){const r=k>=4?84:70,x=cx+r*Math.cos(a*Math.PI/180),y=cy+r*Math.sin(a*Math.PI/180);o+=`<circle cx="${x}" cy="${y}" r="3.5" fill="#c2410c"/>`}
  o+=`<circle cx="${cx+40}" cy="${cy-98}" r="9" fill="#fff" stroke="#000"/><text x="${cx+54}" y="${cy-112}" font-size="12" fill="#000">1er GP</text>`;
  if(k<=5)o+=`<line x1="${cx-14}" y1="${cy-26}" x2="${cx+14}" y2="${cy-26}" stroke="#be185d" stroke-width="6" stroke-linecap="round"/><text x="${cx}" y="${cy-38}" font-size="12" text-anchor="middle" fill="#000">métaphase II</text>`;
  if(k>=5)o+=`<circle cx="${cx+18}" cy="${cy-100}" r="7" fill="#fff" stroke="#000"/><text x="${cx-36}" y="${cy-114}" font-size="12" fill="#000">2e GP</text>`;
  const sp=(x,y,rot,acr)=>`<g transform="translate(${x},${y}) rotate(${rot})"><ellipse cx="0" cy="0" rx="12" ry="8" fill="#fff" stroke="#0f766e" stroke-width="2"/>${acr?'':'<path d="M-12,-6 q-6,6 0,12" fill="#0f766e" opacity=".5"/>'}<path d="M12,0 q12,-8 24,0 t24,0 t24,0" fill="none" stroke="#0f766e" stroke-width="2"/></g>`;
  const pos=[[60,70,30,0],[150,96,32,0],[166,112,32,1],[200,140,32,1]];
  if(k<=3)o+=sp(...pos[k]);
  if(k===2)o+=`<g stroke="#c2410c" stroke-width="2"><line x1="160" y1="106" x2="150" y2="98"/><line x1="158" y1="114" x2="146" y2="116"/><line x1="166" y1="102" x2="162" y2="90"/></g>`;
  if(k>=4)o+=sp(60,250,-30,0)+`<text x="40" y="290" font-size="13" fill="#c4161c" font-weight="700">bloqué</text>`;
  if(k>=5&&k<=6)o+=`<circle cx="${cx-26}" cy="${cy+6}" r="${k===6?18:12}" fill="#e3f2f4" stroke="#0f766e" stroke-width="2"/>`;
  if(k===6)o+=`<circle cx="${cx+26}" cy="${cy-4}" r="18" fill="#fbe4ee" stroke="#be185d" stroke-width="2"/><text x="${cx-26}" y="${cy+42}" font-size="12" text-anchor="middle" fill="#000">♂ n</text><text x="${cx+26}" y="${cy+32}" font-size="12" text-anchor="middle" fill="#000">♀ n</text>`;
  if(k===7)o+=`<circle cx="${cx}" cy="${cy}" r="26" fill="#f1e9fb" stroke="#7e22ce" stroke-width="2.5"/><text x="${cx}" y="${cy+5}" font-size="15" text-anchor="middle" fill="#000" font-weight="700">2n</text>`;
  o+=`<text x="16" y="24" font-size="16" font-weight="700" fill="#000">${k+1}. ${esc(FS[k][0])}</text>`;
  $('#fSvg').innerHTML=o;$('#fTxt').textContent=FS[k][1];
}

/* ---------- frises ---------- */
$$('.frise').forEach(f=>{f.innerHTML='<ol>'+FR[f.dataset.frise].map(([a,b])=>`<li><b>${a}</b><span>${b}</span></li>`).join('')+'</ol>'});

/* ---------- sommaire de chaque fiche ---------- */
$$('.fiche').forEach(sec=>{
  const n=sec.id.slice(1);let k=0;const items=[];
  sec.querySelectorAll('.fbody h3, .fbody .bac>.t, .fbody .box>.t, .fbody .trap>.t, .fbody .lien>.t').forEach(h=>{
    const host=h.matches('h3')?h:h.parentElement;
    const label=(h.matches('h3')?[...h.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join(''):h.textContent).trim();
    if(!label)return;
    host.id=host.id||`f${n}-${++k}`;items.push([host.id,label]);
  });
  const list=items.map(([id,l])=>`<li><a href="#${id}">${esc(l)}</a></li>`).join('');
  const toc=sec.querySelector('.toc');if(toc)toc.innerHTML=`<h4>Dans cette fiche</h4><ol style="list-style:none;padding:0;margin:0">${list}</ol>`;
  const m=sec.querySelector('details.toc-m');if(m){m.querySelector('summary').textContent=`Dans cette fiche · ${items.length} parties`;m.insertAdjacentHTML('beforeend',`<ol>${list}</ol>`);m.addEventListener('click',e=>{if(e.target.closest('a'))m.open=false})}
  if('IntersectionObserver' in window&&toc){const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){toc.querySelectorAll('a').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))}})},{rootMargin:'-80px 0px -65% 0px'});items.forEach(([id])=>io.observe(document.getElementById(id)))}
});

/* ---------- recherche ---------- */
const q=$('#q'),res=$('#res');
const idx=[];$$('.fiche').forEach(sec=>{const t=sec.querySelector('h2').textContent;sec.querySelectorAll('.fbody p, .fbody li, .fbody tr, .fbody h3, .legend>div').forEach(el=>{const tx=el.cells?[...el.cells].map(c=>c.textContent).join(' · '):el.textContent;idx.push({sec:sec.id,t,el,txt:tx,n:norm(tx)})})});
q.addEventListener('input',()=>{
  const v=norm(q.value);if(v.length<2){res.hidden=true;return}
  const hits=idx.filter(x=>x.n.includes(v)).slice(0,14);
  res.innerHTML=hits.length?hits.map(h=>{const p=h.n.indexOf(v),a=Math.max(0,p-40);const sn=h.txt.slice(a,p+v.length+60);return `<button type="button" data-i="${idx.indexOf(h)}"><b>${esc(h.t)}</b><br>${a?'…':''}${esc(sn.slice(0,p-a))}<mark>${esc(sn.slice(p-a,p-a+v.length))}</mark>${esc(sn.slice(p-a+v.length))}…</button>`}).join(''):'<button type="button" disabled>Aucun résultat</button>';
  res.hidden=false;
});
q.addEventListener('keydown',e=>{if(e.key==='Escape'){res.hidden=true;q.blur()}if(e.key==='Enter'){res.querySelector('[data-i]')?.click()}});
res.addEventListener('click',e=>{const b=e.target.closest('[data-i]');if(!b)return;const h=idx[+b.dataset.i];res.hidden=true;q.blur();location.hash=h.sec;setTimeout(()=>{const dt=h.el.closest('details');if(dt)dt.open=true;h.el.scrollIntoView({block:'center'});h.el.classList.remove('flash');void h.el.offsetWidth;h.el.classList.add('flash')},60)});
document.addEventListener('click',e=>{if(!e.target.closest('.srch'))res.hidden=true});

/* ---------- cartes-mémoire ---------- */
const saveRev=()=>{store.set('svt-revoir',[...revoir].join(','));paint()};
let fcOrder=null,fcI=0,fcFlip=false,fcKnown=0;
function fcRender(){
  if(!fcOrder){const r=[...revoir].filter(i=>CARDS[i]),o=shuffle(CARDS.map((_,i)=>i).filter(i=>!revoir.has(i)));fcOrder=shuffle(r).concat(o);fcI=0;fcKnown=0}
  if(fcI>=fcOrder.length){$('#fc').innerHTML=`<p class="q">Paquet terminé.</p><p class="a">${fcKnown} sues sur ${fcOrder.length} · ${revoir.size} à revoir.</p>`;$('#fcRow').innerHTML='<button class="bt pri" type="button" id="fcAgain">Recommencer</button>';$('#fcAgain').onclick=()=>{fcOrder=null;fcRender()};$('#fcStats').innerHTML='';return}
  const c=CARDS[fcOrder[fcI]];
  $('#fc').innerHTML=`<p class="q">${esc(c.q)}</p>${fcFlip?`<p class="a">${esc(c.a)}</p>`:''}`;
  $('#fcRow').innerHTML=fcFlip?'<button class="bt okb" type="button" id="fcY">Je savais</button><button class="bt kob" type="button" id="fcN">À revoir</button>':'<button class="bt pri" type="button" id="fcF">Retourner</button>';
  if(fcFlip){$('#fcY').onclick=()=>{revoir.delete(fcOrder[fcI]);fcKnown++;next()};$('#fcN').onclick=()=>{revoir.add(fcOrder[fcI]);next()}}else $('#fcF').onclick=()=>{fcFlip=true;fcRender();$('#fcY')?.focus()};
  $('#fcStats').innerHTML=`<span><b>${fcI+1}</b> / ${fcOrder.length}</span><span><b>${revoir.size}</b> à revoir</span><span class="kbd">Espace : retourner · ← à revoir · → je savais</span>`;
  function next(){saveRev();fcI++;fcFlip=false;fcRender()}
}
document.addEventListener('keydown',e=>{if($('#cartes').hidden||e.target.closest('input'))return;if(e.key===' '){e.preventDefault();$('#fcF')?.click()}if(e.key==='ArrowRight')$('#fcY')?.click();if(e.key==='ArrowLeft')$('#fcN')?.click()});

/* ---------- vrai / faux ---------- */
const vfState={};
function vfStart(){vfState.order=shuffle(VF.map((_,i)=>i));vfState.i=0;vfState.ok=0;vfState.ans=null;vfRender()}
function vfRender(){
  const s=vfState;if(s.i>=s.order.length){$('#vf').innerHTML=`<p class="big">${s.ok} / ${s.order.length}</p><p class="a">bonnes réponses</p>`;$('#vfRow').innerHTML='<button class="bt pri" type="button" id="vfA">Rejouer</button>';$('#vfA').onclick=vfStart;$('#vfStats').innerHTML='';return}
  const c=VF[s.order[s.i]];
  $('#vf').innerHTML=`<p class="q">${esc(c.s)}</p>`+(s.ans===null?'':`<p class="fb ${s.ans===c.v?'good':'bad'}">${s.ans===c.v?'Bien vu. ':'Raté. '}${esc(c.e)}</p>`);
  $('#vfRow').innerHTML=s.ans===null?'<button class="bt okb" type="button" data-v="1">Vrai</button><button class="bt kob" type="button" data-v="0">Faux</button>':'<button class="bt pri" type="button" id="vfN">Suivante</button>';
  if(s.ans===null)$$('#vfRow [data-v]').forEach(b=>b.onclick=()=>{s.ans=+b.dataset.v;if(s.ans===c.v)s.ok++;vfRender();$('#vfN').focus()});else $('#vfN').onclick=()=>{s.i++;s.ans=null;vfRender()};
  $('#vfStats').innerHTML=`<span><b>${s.i+1}</b> / ${s.order.length}</span><span><b>${s.ok}</b> justes</span>`;
}

/* ---------- module QCM ---------- */
let QD=null,qLoading=null,qTimer=null;
const qs={cfg:JSON.parse(store.get('svt-qcm-cfg')||'null')||{theme:'all',n:10},run:null};
if(!qs.cfg||typeof qs.cfg!=='object')qs.cfg={theme:'all',n:10};
const saveErr=()=>{store.set('svt-qcm-err',[...qErr].sort((a,b)=>a-b).join(','));paint()};
function qLoad(){
  if(QD)return Promise.resolve(QD);
  if(qLoading)return qLoading;
  const viaScript=()=>new Promise((ok,ko)=>{if(window.QCM_DATA)return ok(window.QCM_DATA);const s=document.createElement('script');s.src='qcm.js';s.onload=()=>window.QCM_DATA?ok(window.QCM_DATA):ko(new Error('qcm.js vide'));s.onerror=()=>ko(new Error('qcm.js introuvable'));document.head.append(s)});
  qLoading=fetch('qcm.json').then(r=>{if(!r.ok)throw new Error(r.status);return r.json()}).catch(viaScript).then(d=>{QD=d;QD.byN=new Map(d.questions.map(x=>[x.n,x]));[...qErr].forEach(n=>{if(!QD.byN.has(n))qErr.delete(n)});return d});
  return qLoading;
}
function qcmEnter(){
  const app=$('#qcmApp');
  qLoad().then(()=>{if(!qs.run)qSetup();else if(qs.run.i<qs.run.list.length)qRender();}).catch(e=>{app.innerHTML=`<p class="fb bad">Impossible de charger les QCM (${esc(e.message)}). Ouvre le site depuis GitHub Pages ou garde les fichiers <b>qcm.json</b>, <b>qcm.js</b> et <b>qcm-img/</b> à côté de index.html.</p>`});
}
function qcmLeave(){clearInterval(qTimer);qTimer=null}
function qPool(theme){
  const all=QD.questions;
  if(theme==='err')return all.filter(x=>qErr.has(x.n));
  if(theme==='all')return all;
  return all.filter(x=>x.theme===theme);
}
function qSetup(){
  qcmLeave();qs.run=null;
  const c=qs.cfg;if(c.theme==='err'&&!qErr.size)c.theme='all';
  const errIn=t=>QD.questions.filter(x=>x.theme===t&&qErr.has(x.n)).length;
  const chip=(val,id,name,sub)=>`<label class="chip"><input type="radio" name="qth" value="${val}" ${c.theme===val?'checked':''} ${val==='err'&&!qErr.size?'disabled':''}><span class="cid">${id}</span><span><b>${esc(name)}</b><small>${sub}</small></span></label>`;
  const ch1=QD.themes.filter(t=>t.id.startsWith('1')),ch2=QD.themes.filter(t=>t.id.startsWith('2'));
  const tchips=arr=>arr.map(t=>{const n=t.last-t.first+1,e=errIn(t.id);return chip(t.id,t.id,t.name,`QCM ${t.first}–${t.last} · ${n} questions${e?` · <b style="color:var(--ko)">${e} à revoir</b>`:''}`)}).join('');
  $('#qcmApp').innerHTML=`<div class="qsetup">
  <fieldset><legend>Programme</legend><div class="chips">${chip('all','★','Tout le programme',`${QD.questions.length} QCM · tes erreurs passent en premier`)}${chip('err','✗','Mes erreurs',qErr.size?`${qErr.size} QCM ratées à retravailler`:'Aucune erreur enregistrée pour l’instant')}</div></fieldset>
  <fieldset><legend>Chapitre 1 · Reproduction humaine</legend><div class="chips">${tchips(ch1)}</div></fieldset>
  <fieldset><legend>Chapitre 2 · Génétique humaine</legend><div class="chips">${tchips(ch2)}</div></fieldset>
  <fieldset><legend>Nombre de questions</legend><div class="seg">${[10,20,40].map(n=>`<label><input type="radio" name="qn" value="${n}" ${c.n===n?'checked':''}>${n}</label>`).join('')}</div></fieldset>
  <div class="row" style="margin-top:0"><button class="bt pri" type="button" id="qGo">Commencer</button><span class="kbd" id="qInfo"></span></div></div>`;
  const info=()=>{const th=$('input[name=qth]:checked').value,n=+$('input[name=qn]:checked').value;const p=qPool(th).length;$('#qInfo').textContent=`${Math.min(n,p)} questions · ${p} disponibles`};
  $$('#qcmApp input').forEach(i=>i.addEventListener('change',info));info();
  $('#qGo').onclick=()=>{qs.cfg={theme:$('input[name=qth]:checked').value,n:+$('input[name=qn]:checked').value};store.set('svt-qcm-cfg',JSON.stringify(qs.cfg));qStart()};
}
function qStart(){
  const pool=qPool(qs.cfg.theme);
  const pri=shuffle(pool.filter(x=>qErr.has(x.n))),rest=shuffle(pool.filter(x=>!qErr.has(x.n)));
  const list=pri.concat(rest).slice(0,qs.cfg.n).map(x=>x.n);
  qs.run={list,i:0,res:[],graded:false,chosen:new Set(),t0:Date.now()};
  qRender();window.scrollTo(0,0);
}
const qTick=()=>{const el=$('#qT');if(el&&qs.run)el.textContent=mmss(Math.floor((Date.now()-qs.run.t0)/1000))};
const themeName=id=>(QD.themes.find(t=>t.id===id)||{}).name||'';
function qSrc(x){return `<p class="qsrc"><span class="qn">QCM ${x.n}</span><span>Bac ${x.year} · ${esc(x.section)} · ${esc(x.session)}</span><span>${esc(x.code)}</span></p>`}
function qFigs(x){return x.imgs.map((im,k)=>`<figure class="qfig"><button type="button" data-zoom="${esc(im.src)}" aria-label="Agrandir le document"><img src="${esc(im.src)}" width="${im.w}" height="${im.h}" alt="Document de la QCM ${x.n}${x.imgs.length>1?' ('+(k+1)+')':''}" loading="lazy"></button><figcaption>Document · touche pour agrandir</figcaption></figure>`).join('')}
function qExpl(x){
  const b=(cls,t,v)=>v?`<div class="blk ${cls}"><h4>${t}</h4><p>${esc(v)}</p></div>`:'';
  return `<div class="expl">${b('','Explication',x.expl)}${b('pg','Pièges',x.pieges)}${b('','Remarque',x.remarque)}${b('','Lire le document',x.document)}${x.meme?`<p class="meme">${esc(x.meme)}</p>`:''}</div>`;
}
function qRender(){
  const r=qs.run;const x=QD.byN.get(r.list[r.i]);const N=r.list.length;
  const props=Object.entries(x.props).map(([L,t])=>{
    let cls='',mk='';
    if(r.graded){const good=x.answer.includes(L),ch=r.chosen.has(L);if(good&&ch){cls='right';mk='Juste'}else if(good){cls='missed';mk='Oubliée'}else if(ch){cls='wrong';mk='Fausse'}}
    return `<li><label class="prop ${cls}"><input type="checkbox" value="${L}" ${r.chosen.has(L)?'checked':''} ${r.graded?'disabled':''}><span class="L">${L}</span><span class="tx">${esc(t)}</span>${mk?`<span class="mk">${mk}</span>`:''}</label></li>`}).join('');
  const ok=r.graded&&r.res[r.i]?.ok;
  $('#qcmApp').innerHTML=`<div class="qbar"><span>${r.i+1} / ${N}</span><div class="meter"><i style="width:${(r.i+(r.graded?1:0))/N*100}%"></i></div><span>${r.res.filter(z=>z.ok).length} juste${r.res.filter(z=>z.ok).length>1?'s':''}</span><span class="tmr" id="qT">00:00</span></div>
  <article class="qcard" aria-live="polite">${qSrc(x)}<p class="kbd" style="margin:-6px 0 10px">${esc(x.theme)} · ${esc(themeName(x.theme))}${qErr.has(x.n)&&!r.graded?' · <b style="color:var(--ko)">ratée la dernière fois</b>':''}</p>
  <p class="qstem">${esc(x.stem)}</p>${qFigs(x)}
  <ul class="props ${r.graded?'graded':''}">${props}</ul>
  ${r.graded?`<p class="verdict ${ok?'good':'bad'}">${ok?'✓ Juste':'✗ Faux'} · réponse : ${x.answer.split('').join(', ')}</p>${qExpl(x)}`:'<p class="kbd" style="margin:12px 0 0">Une ou deux propositions justes · clavier : A à D puis Entrée</p>'}
  </article>
  <div class="row">${r.graded?`<button class="bt pri" type="button" id="qNext">${r.i+1<N?'Question suivante →':'Voir le résultat'}</button>`:`<button class="bt pri" type="button" id="qVal" ${r.chosen.size?'':'disabled'}>Valider</button>`}<button class="bt" type="button" id="qStop">Arrêter</button></div>`;
  $$('#qcmApp .prop input').forEach(i=>i.addEventListener('change',()=>{i.checked?r.chosen.add(i.value):r.chosen.delete(i.value);$('#qVal').disabled=!r.chosen.size}));
  $('#qVal')&&($('#qVal').onclick=qGrade);
  $('#qNext')&&($('#qNext').onclick=()=>{r.i++;r.graded=false;r.chosen=new Set();if(r.i>=N)qEnd();else{qRender();window.scrollTo(0,0)}});
  $('#qStop').onclick=()=>{if(r.res.length)qEnd();else qSetup()};
  if(!qTimer)qTimer=setInterval(qTick,1000);qTick();
}
function qGrade(){
  const r=qs.run;if(r.graded||!r.chosen.size)return;const x=QD.byN.get(r.list[r.i]);
  const ch=[...r.chosen].sort().join('');const ok=ch===x.answer;
  r.res[r.i]={n:x.n,ok,chosen:ch};r.graded=true;
  if(ok)qErr.delete(x.n);else qErr.add(x.n);saveErr();
  qRender();$('#qNext')?.focus({preventScroll:true});
  $('.verdict')?.scrollIntoView({block:'nearest',behavior:'smooth'});
}
function qEnd(){
  qcmLeave();const r=qs.run;const done_=r.res.filter(Boolean);const ok=done_.filter(z=>z.ok).length;const sec=Math.floor((Date.now()-r.t0)/1000);
  const miss=done_.filter(z=>!z.ok);
  r.i=r.list.length;
  $('#qcmApp').innerHTML=`<div class="qcard qend"><p class="kbd">${esc(qs.cfg.theme==='all'?'Tout le programme':qs.cfg.theme==='err'?'Mes erreurs':qs.cfg.theme+' · '+themeName(qs.cfg.theme))}</p>
  <p class="big">${ok} / ${done_.length}</p><p style="margin:6px 0 0">${done_.length?Math.round(ok/done_.length*100):0} % de réponses exactes · ${Math.floor(sec/60)} min ${sec%60} s · ${done_.length?Math.round(sec/done_.length):0} s par question</p>
  ${miss.length?`<h3 style="margin:22px 0 4px;font-size:20px">À revoir (${miss.length}) — ajoutées à « Mes erreurs »</h3><ul class="misslist">${miss.map(z=>{const x=QD.byN.get(z.n);return `<li><details><summary><small>QCM ${x.n} · Bac ${x.year} · ${esc(x.section)} · ${esc(x.session)} — ta réponse : ${z.chosen.split('').join(', ')} · juste : ${x.answer.split('').join(', ')}</small>${esc(x.stem)}</summary><div class="in">${qFigs(x)}<ul class="props graded">${Object.entries(x.props).map(([L,t])=>{const g=x.answer.includes(L),c=z.chosen.includes(L);const cls=g&&c?'right':g?'missed':c?'wrong':'';return `<li><div class="prop ${cls}"><span class="L">${L}</span><span class="tx">${esc(t)}</span></div></li>`}).join('')}</ul>${qExpl(x)}</div></details></li>`}).join('')}</ul>`:'<p class="verdict good" style="margin-top:18px">Aucune erreur. Bravo !</p>'}
  </div>
  <div class="row"><button class="bt pri" type="button" id="qAgain">Nouvelle série (même réglage)</button>${qErr.size?`<button class="bt" type="button" id="qErrGo">Revoir mes erreurs (${qErr.size})</button>`:''}<button class="bt" type="button" id="qBack">Changer de thème</button></div>`;
  $('#qAgain').onclick=qStart;$('#qBack').onclick=qSetup;
  $('#qErrGo')&&($('#qErrGo').onclick=()=>{qs.cfg.theme='err';store.set('svt-qcm-cfg',JSON.stringify(qs.cfg));qStart()});
  window.scrollTo(0,0);
}
document.addEventListener('keydown',e=>{
  if($('#qcm').hidden||!qs.run||qs.run.i>=qs.run.list.length||e.target.closest('input[type=search],input[type=text]')||e.ctrlKey||e.metaKey||e.altKey)return;
  const k=e.key.toUpperCase();
  if(!qs.run.graded&&'ABCD'.includes(k)&&k.length===1){const i=$(`#qcmApp .prop input[value=${k}]`);if(i){i.checked=!i.checked;i.dispatchEvent(new Event('change'))}}
  if(e.key==='Enter'&&!e.target.closest('button,summary,a')){e.preventDefault();(qs.run.graded?$('#qNext'):$('#qVal'))?.click()}
});
document.addEventListener('click',e=>{const z=e.target.closest('[data-zoom]');if(!z)return;const lb=document.createElement('div');lb.className='lightbox';lb.setAttribute('role','dialog');lb.setAttribute('aria-label','Document agrandi');lb.innerHTML=`<img src="${z.dataset.zoom}" alt="">`;lb.tabIndex=-1;const close=()=>{lb.remove();z.focus()};lb.onclick=close;lb.onkeydown=ev=>{if(ev.key==='Escape')close()};document.body.append(lb);lb.focus()});

/* ---------- téléphone : tiroir des fiches, glisser ---------- */
const drawer=$('#drawer');
$('#tabF').addEventListener('click',()=>{drawer.hidden=false;drawer.querySelector('a.on,a')?.focus()});
drawer.addEventListener('click',e=>{if(e.target===drawer||e.target.closest('a'))drawer.hidden=true});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!drawer.hidden)drawer.hidden=true});
let tx=0,ty=0;
$$('.fiche').forEach(sec=>{
  sec.addEventListener('touchstart',e=>{tx=e.touches[0].clientX;ty=e.touches[0].clientY},{passive:true});
  sec.addEventListener('touchend',e=>{if(e.target.closest('.widget,.tw,.frise,input,.mapscroll,.paper'))return;const dx=e.changedTouches[0].clientX-tx,dy=e.changedTouches[0].clientY-ty;if(Math.abs(dx)>80&&Math.abs(dy)<50){const n=+sec.id.slice(1)+(dx<0?1:-1);if(n>=1&&n<=9)location.hash='f'+n}},{passive:true});
});
window.addEventListener('beforeprint',()=>{$$('details.case').forEach(d=>d.open=true);$$('.bac.holes .trous-btn').forEach(b=>b.click())});
paint();show();
}
