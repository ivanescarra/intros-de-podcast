import {T,W,H,FPS,C,cl,mix,lin,sm,ss,exO,cuO,cuI,io,atras,rnd,pulso,ren,cam,Plano,Linea,Escena,mira,acaba,limpia,ola,junta,apaga,aCamara,cae,humo,tarjeta,lienzo,ajusta,proyecta,hex,pase,CREMA,ROJO,TINTA,AMBAR} from './motor.js';
import * as D from './dibujos.js'; import {puertas} from './puertas.js';
const F0={A:0,B:130,C:224,D:330,E:394,F:523,G:621,H:745,I:790,J:832,Z:996},DUR_F=1086;
await Promise.all(["700 40px 'Bodoni 72'","italic 500 40px 'Bodoni 72'","40px 'HelveticaNeue-CondensedBlack'","800 40px Inter","500 40px 'Helvetica Neue'"].map(f=>document.fonts.load(f,'aé€'))).catch(()=>0);
const V3=(a,b,c)=>new T.Vector3(a,b,c), mezV=(v,a,b,u)=>v.set(mix(a[0],b[0],u),mix(a[1],b[1],u),mix(a[2],b[2],u));
const S={};const CUADRO={G1:[.90,.69,.122,.315],G2:[.812,.725,.106,.245]};const conCuadro=(p,c)=>{p.pu.cu.value.set(...CUADRO[c]);return p};
const nueva=()=>{const e=new Escena();e.L={};e.lin=(k,o,capa='detras')=>{const l=new Linea(o);e[capa].add(l.g);return e.L[k]=l};e.pon=p=>{e.pared.clear();e.pers.clear();e.pared.add(p.pared);e.pers.add(p.pers);e.P=p};e.luz=(p,f=p)=>{e.P.pu.luz.value=p;e.P.fu.luz.value=f};return e};
const bill=D.billete();const billetes=(e,n,z0,z1,w=520)=>[...Array(n)].map((_,i)=>{const b=tarjeta(bill,w*1.25,w*1.25*920/1500,{seg:1});b.userData={i,z:mix(z0,z1,rnd(i*3.1+z0))};e.delante.add(b);return b});
const vuela=(b,t,t0,d,x0,x1,y0,y1,blur)=>{const u=(t-t0)/d;b.visible=u>0&&u<1;if(!b.visible)return;const i=b.userData.i;b.position.set(mix(x0,x1,u)+40*Math.sin(u*7+i),mix(y0,y1,u*(.75+.25*u))+26*Math.sin(u*9+i*2),b.userData.z);b.rotation.set(u*4.2+i,u*3.1+i*1.7,u*2.4+i*.9);b.u.blur.value=blur;b.u.op.value=Math.min(1,ss(u,0,.08)*(1-ss(u,.94,1)))};
/* ───────── A · Antonio: medio millón ───────── */
{const e=S.A=nueva();const p1=new Plano('A1',{cx:730,cy:446,px:.295,py:.41,w:1760}),p2=new Plano('A2',{cx:852,cy:465,px:.285,py:.44,w:1400});
 e.lin('a',{t:'Gastarte',px:146,x:890,y:290,z:-260,ry:-.10});
 e.lin('n',{t:'0 €',chars:'0123456789.',f:'fina',px:218,x:1312,y:590,z:-360,al:'cen',ry:-.10,kl:.12});
 e.lin('b',{t:'en una casa',px:146,x:1010,y:800,z:-240,ry:-.10});
 e.lin('c',{t:'porque es la que más',px:74,x:0,y:0,z:0,col:TINTA,kl:0,sombra:0});e.lin('c2',{t:'te gusta',px:122,x:0,y:0,z:0,col:'#d3192c',kl:0,sombra:0});
 e.lin('d',{t:'es la',px:128,x:1048,y:176,z:-240,ry:-.08});const w1=735;
 e.lin('e',{t:'PEOR',f:'cond',px:ajusta('PEOR','cond',w1),x:1046,y:580,z:-300,ry:-.08});e.lin('f',{t:'DECISIÓN',f:'cond',px:ajusta('DECISIÓN','cond',w1),x:1046,y:836,z:-300,ry:-.08});
 e.lin('g',{t:'financiera',px:128,x:1782,y:962,z:-200,al:'der',ry:-.08,col:ROJO,kl:.1});
 const gir=new T.Group(),fc=tarjeta(D.ficha(),900,900*1160/1640,{kl:0}),c0=tarjeta(D.corazonC(0),120,120),c1=tarjeta(D.corazonC(1),120,120);fc.position.set(450,0,0);c0.position.set(800,230,6);c1.position.set(800,230,8);gir.add(fc,c0,c1);for(const[k,y]of[['c',-206],['c2',-292]]){const l=e.L[k];gir.add(l.g);l.g.position.set(40,y,6);l.g.rotation.set(0,0,0);l.g.scale.setScalar(1);l.L.forEach(m=>m.renderOrder=30)}fc.renderOrder=10;c0.renderOrder=11;c1.renderOrder=12;const kk=(C+420)/C;gir.position.set((905-960)*kk,(540-450)*kk,-420);gir.scale.setScalar(kk*.90);e.detras.add(gir);e.dur=130;
 e.f=async k=>{const t=k/FPS,L=e.L;const p=k<80?p1:p2;e.pon(p);await p.carga(k<80?Math.max(0,k):k-80);
  if(k<80)mira({z:ss(t,0,3.6)*165+t*14,x:-40+t*25,y:10-t*6,ry:-.010+t*.004},t);else mira({z:30+(t-3.3)*62,x:20-(t-3.3)*20,ry:.006-(t-3.3)*.004},t);
  let n=Math.round(500000*io(lin(t,.46,1.36))/1000)*1000;if(t>1.34)n=500000;L.n.pon((n>=1000?(n/1000|0)+'.000':'0')+' €');
  L.a.anima(junta(ola(t,.02,{d:.5})(118),apaga(t,1.80,.26,.008)));
  const cr=1+.07*lin(t,.4,1.7);L.n.g.scale.setScalar(L.n.k*cr);L.n.anima(junta(i=>({o:ss(t,.42,.56),b:12*(1-ss(t,.42,.7))}),apaga(t,1.82,.24)));
  L.b.anima(junta(ola(t,1.26,{d:.40,st:.014})(118),apaga(t,1.84,.22,.005)));
  const ab=exO(lin(t,1.80,2.42)),ce=cuI(lin(t,2.72,3.10));gir.visible=t>1.78&&t<3.12;gir.rotation.y=-1.50*(1-ab)-.16*ab*(1-ce)+1.45*ce*-1;gir.position.z=-420+60*lin(t,1.7,3);[fc,c0,c1].forEach(o=>{o.u.op.value=ss(t,1.78,1.88);o.u.luz.value=mix(.5,1,ab)*(1-.6*ce)});
  const la=t<2.44?0:1+.32*Math.exp(-(t-2.44)*7)*Math.sin((t-2.44)*24+1.2);c1.visible=t>=2.44;c1.scale.setScalar(la||1);
  L.c.anima(junta(ola(t,1.92,{st:.014,d:.42,dy:.3,c0:1})(60),apaga(t,2.84,.2)));L.c2.anima(junta(ola(t,2.26,{st:.026,d:.42,dy:.3,c0:1})(100),apaga(t,2.86,.2)));
  L.d.anima(junta(ola(t,2.84,{d:.4})(110),apaga(t,5.37,.05)));const tm=(i)=>({x:0});
  L.e.anima(junta((i)=>{const u=lin(t,3.20+i*.035,3.46+i*.035);return{o:sm(u*2),y:-(1-exO(u))*90,b:(1-u)*22,c:mix(.4,1,u)}},apaga(t,5.37,.05)));
  L.f.anima(junta((i)=>{const u=lin(t,3.50+i*.026,3.80+i*.026);return{o:sm(u*2),y:(1-exO(u))*70,b:(1-u)*18,c:mix(.3,1,u)}},apaga(t,5.37,.05)));
  L.g.anima(junta(ola(t,3.98,{d:.5,st:.03,dy:.4})(150),i=>({c:1.15}),apaga(t,5.37,.05)));
  const on=ss(t,-.16,.16),pe=ss(t,2.90,3.30),of=1;e.luz(on*mix(1,.46,pe)*of*(1+.5*pulso(t,3.33,.03,.12)),ss(t,-.16,.18)*mix(1,.90,pe)*of);p.fu.lado.value.set(1,mix(1,.72,pe));p.fu.rim.value=.72*.55;mezV(p.pu.tinte.value,[1,1,1],[1.12,.62,.80],pe);
  return[e.render(),{vin:mix(.62,1.15,pe),glow:.16}]}}
/* ───────── cámara general (mesa) ───────── */
const GEN={cx:1280,cy:720,px:.5,py:.5,w:2480};
/* ───────── B · Javier: el corazón ───────── */
{const e=S.B=nueva();const p=new Plano('B',GEN);e.pon(p);
 e.lin('a',{t:'con el',px:128,x:345,y:186,z:-560});e.lin('b',{t:'corazón',px:300,x:800,y:336,z:-560,al:'cen',kl:.35,col:'#ffe9e2'});
 e.lin('c',{t:'es cuando',px:90,x:800,y:430,z:-540,al:'cen'});e.lin('c2',{t:'se cometen',px:90,x:800,y:514,z:-540,al:'cen'});
 e.lin('d',{t:'MAYORES',f:'cond',px:ajusta('MAYORES','cond',640),x:800,y:250,z:-560,al:'cen'});e.lin('e',{t:'ERRORES',f:'cond',px:ajusta('ERRORES','cond',860),x:800,y:560,z:-560,al:'cen'});
 e.f=async k=>{const t=k/FPS,L=e.L;await p.carga(cl(k,0,101));mira({z:60+t*62+260*io(lin(t,2.25,3.4))*0,x:-10+t*16,y:20+t*9},t);
  const la=Math.max(pulso(t,1.02,.05,.13),.75*pulso(t,1.30,.05,.16)),la2=Math.max(pulso(t,1.80,.05,.13),.7*pulso(t,2.06,.05,.16)),ro=ss(t,.92,1.15)*(1-ss(t,2.22,2.5)),er=ss(t,3.10,3.3);
  L.a.anima(junta(ola(t,.26,{d:.5})(104),apaga(t,1.05,.3)));L.b.g.scale.setScalar(L.b.k*(1+.05*lin(t,1,2.4)+.035*la+.03*la2));
  L.b.anima((i,n,q)=>{const h=humo(t,.90,{d:.70,st:.035})(i),s=lin(t,2.16+i*.02,2.52+i*.02);return{o:h.o*(1-sm(s)),d:Math.max(h.d||0,s*.9),c:1+.35*(la+la2),y:-40*s}});
  L.c.anima(junta(ola(t,1.22,{d:.42,st:.026})(82),apaga(t,2.20,.22)));L.c2.anima(junta(ola(t,1.56,{d:.42,st:.026})(82),apaga(t,2.23,.22)));
  L.d.anima(i=>{const u=lin(t,2.36+i*.03,2.72+i*.03);return{o:sm(u*2),y:-(1-exO(u))*70,b:(1-u)*18,c:mix(.3,1,u)}});
  L.e.anima(i=>{const u=lin(t,3.06+i*.02,3.32+i*.02);const r={o:sm(u*2),y:(1-exO(u))*80,b:(1-u)*18,c:mix(.3,1,u)};if(i===4){const g=t-3.42;if(g>0){const a=.40*(1-Math.exp(-g*7)*Math.cos(g*15));r.rz=-a;r.y+=46*(1-Math.exp(-g*9)*Math.cos(g*15));r.x=16*(1-Math.exp(-g*9));r.col=hex(ROJO);r.c=1.15}}return r});
  const on=mix(.55,1,ss(t,-.02,.20));e.luz(on*mix(1.05,.92,ro)*(1+.55*la+.45*la2)*(1-.25*er),on*mix(1,.84,ro)*(1-.08*er));mezV(p.pu.tinte.value,[1,1,1],[2.1,.42,.60],ro);mezV(p.fu.tinte.value,[1,1,1],[1.10,.80,.84],ro);p.fu.rim.value=.72*.7;
  return[e.render(),{vin:mix(.75,1.05,Math.max(ro,er)),glow:.18}]}}
/* ───────── C · Antonio: 10, 20, 30.000 € en arras ───────── */
{const e=S.C=nueva();const p=new Plano('C',GEN);e.pon(p);const de={x:250,y:176,z:800};
 e.lin('a',{t:'se te queda una',px:96,x:88,y:196,z:-500,desde:de});e.lin('b',{t:'cara de tonto',chars:'_',px:152,x:86,y:356,z:-500,desde:de});e.lin('c',{t:'porque encima',px:96,x:88,y:196,z:-500,desde:de});e.lin('c2',{t:'VAS A PERDER',f:'cond',px:ajusta('VAS A PERDER','cond',680),x:92,y:400,z:-500,desde:de});
 const N=[['10.000',170],['20.000',200],['30.000 €',226]].map(([x,px],i)=>e.lin('n'+i,{t:x,f:'sans',px,x:828,y:[330,344,356][i],z:-540,al:'cen',kl:.10}));
 e.lin('d',{t:'en arras',px:138,x:828,y:484,z:-520,al:'cen'});
 const B1=billetes(e,7,260,760),bw=tarjeta(bill,1900,1165);bw.userData={i:9,z:900};e.delante.add(bw);
 e.f=async k=>{const t=k/FPS,L=e.L;await p.carga(cl(k+6,0,121));const o=io(lin(t,1.98,3.45)),q=Math.max(0,t)*22;mira({x:mix(de.x,0,o)+mix(-20+t*14,0,o),y:mix(de.y,26,o),z:mix(de.z+q,60+(t-3)*26,o)},t);
  L.a.anima(junta(ola(t,.04,{st:.018,d:.4})(76),apaga(t,1.10,.25)));
  {const n=Math.floor(cl(lin(t,.32,.86))*13.99),cu=(t*2.6%1)<.6||t<.9;const s='cara de tonto'.slice(0,n);const u=t>1.12;L.b.pon(s+(cu&&!u&&n<=13?'_':''));L.b.anima(junta(i=>({}),u?cae(t,1.10,{px:120}):()=>({})))}
  L.c.anima(junta(ola(t,1.30,{st:.018,d:.4})(76),apaga(t,2.04,.2)));L.c2.anima(junta(i=>{const u=lin(t,1.50+i*.02,1.80+i*.02);return{o:sm(u*2),y:(1-exO(u))*60,b:(1-u)*16,c:mix(.3,1,u)}},apaga(t,2.06,.2)));
  const T0=[2.16,2.46,2.84];N.forEach((l,j)=>{const u=lin(t,T0[j],T0[j]+.24),fu=j<2?lin(t,T0[j+1]-.04,T0[j+1]+.16):0;l.g.scale.setScalar(l.k*(mix(1.28,1,exO(u))+(j==2?.05*lin(t,2.9,4.6):0))*(1-.25*fu));l.anima(i=>({o:sm(u*3)*(1-sm(fu)),b:(1-u)*26+fu*18,c:j==2?1.1+.6*Math.exp(-Math.max(0,t-T0[2])*5):1}))});
  L.d.anima(ola(t,3.40,{st:.022,d:.40})(126));
  B1.forEach((b,i)=>vuela(b,t,1.80+i*.30,1.75,[-860,860,-560,980,-1010,700,-380][i],[-620,1010,-760,820,-840,900,-250][i],820,-820,20+b.userData.z*.05));
  {const u=lin(t,4.02,4.66);bw.visible=u>0&&u<1;bw.position.set(mix(1700,-1750,u),mix(-260,190,u),900);bw.rotation.set(.35+u*.5,-.5+u*.7,-.38+u*.55);bw.u.blur.value=58;bw.u.luz.value=.92}
  const g=(a,b)=>pulso(t,a,.03,b),dim=1-.26*ss(t,2.14,2.2)-.18*ss(t,2.44,2.5)-.14*ss(t,2.82,2.9),ro=ss(t,2.80,2.95);e.luz(dim*(1+.5*g(2.16,.09)+.5*g(2.46,.09)+.8*g(2.84,.14)),mix(1,.80,ss(t,2.1,2.9)));mezV(p.pu.tinte.value,[1,1,1],[1.75,.50,.62],ro);p.fu.rim.value=.72*.75;
  return[e.render(),{vin:mix(.7,1.08,ss(t,2.1,3)),glow:.18,niebla:.30*ss(t,2.0,2.7),nc:[.46,.20,.24]}]}}
/* ───────── D · Iván: un piso a medias ───────── */
{const e=S.D=nueva();const p=new Plano('D1',{cx:1178,cy:470,px:.285,py:.42,w:1900});e.pon(p);
 e.lin('a',{t:'un piso',px:140,x:930,y:300,z:-300,ry:-.05});const px=ajusta('A MEDIAS','cond',860);e.lin('m1',{t:'A MEDIAS',f:'cond',px,x:930,y:620,z:-320,ry:-.05});e.lin('m2',{t:'A MEDIAS',f:'cond',px,x:930,y:620,z:-320,ry:-.05});
 e.lin('b',{t:'en una',px:118,x:1128,y:800,z:-280,ry:-.05});e.lin('b2',{t:'pareja',px:118,x:1128,y:916,z:-280,ry:-.05});e.lin('c',{t:'es una',px:132,x:905,y:360,z:-280,ry:-.05});e.lin('d',{t:'LOCURA',f:'cond',px:ajusta('LOCURA','cond',930),x:900,y:790,z:-320,ry:-.05});
 const ra=tarjeta(lienzo(64,8,g=>{g.fillStyle='#ff2d3f';g.fillRect(0,0,64,8)}),1,1);e.detras.add(ra);
 e.f=async k=>{const t=k/FPS,L=e.L;await p.carga(cl(k+6,0,61));const pan=io(lin(t,1.72,2.46));mira({z:10+t*62+pan*750,x:-26+t*24+pan*388,y:-pan*108,ry:(-.008+t*.004)*(1-pan)-.02*pan},t);
  L.a.anima(junta(ola(t,.12,{d:.45})(140),apaga(t,1.62,.2)));const s=atras(lin(t,.98,1.26),2.2)*(t>.98?1:0);
  const en=i=>{const u=lin(t,.56+i*.024,.84+i*.024);return{o:sm(u*2),y:(1-exO(u))*80,b:(1-u)*18,c:mix(.3,1,u)}},sale=junta(aCamara(t,1.58,{d:.40,z:700,x:220}),apaga(t,1.66,.22));
  const uv=.02;L.m1.anima(junta(en,i=>({x:-24*s,y:-20*s,corte:[0,1,uv,2]}),sale));L.m2.anima(junta(en,i=>({x:24*s,y:20*s,corte:[0,1,uv,1]}),sale));
  {const u=lin(t,.94,1.10),k2=(C+318)/C;ra.visible=t>.94&&t<1.66;const w=900*exO(u)*(1-ss(t,1.5,1.64));ra.scale.set(Math.max(1,w)*k2,6*k2,1);ra.position.set((930-960+w/2-10)*k2,(540-478)*k2,-316);ra.rotation.y=-.05;ra.u.luz.value=1.5}
  L.b.anima(junta(ola(t,1.02,{st:.018,d:.36})(104),apaga(t,1.64,.16)));L.b2.anima(junta(ola(t,1.18,{st:.018,d:.34})(104),apaga(t,1.66,.16)));L.c.anima(junta(ola(t,1.72,{st:.02,d:.34})(120),apaga(t,2.14,.18)));
  L.d.anima(i=>{const u=lin(t,1.92+i*.016,2.14+i*.016),q=Math.floor(t*12),a=ss(t,2.1,2.3);return{o:sm(u*2.4),b:(1-u)*18,y:(1-exO(u))*60+a*(rnd(q*3+i)-.5)*30,x:a*(rnd(q*7+i*3)-.5)*18,rz:a*(rnd(q*5+i*2)-.5)*.16,c:1}});
  const lo=ss(t,1.9,2.2);e.luz(mix(1.05,.80,lo),1);p.fu.rim.value=.72*.6;mezV(p.pu.tinte.value,[1,1,1],[1.35,.62,.80],lo);
  return[e.render(),{vin:mix(.62,1,lo)}]};
 e.hueco=()=>{const m=e.L.d.L[1];return proyecta(m)}}
/* ───────── E · Javier: compra el hombre, compra la mujer ───────── */
{const e=S.E=nueva();const p=conCuadro(new Plano('E',{cx:1828,cy:430,px:.735,py:.41,w:1740}),'G1');e.pon(p);
 e.lin('a',{t:'compra',px:138,x:146,y:320,z:-240,ry:.08});e.lin('b',{t:'el hombre',f:'sans',px:178,x:146,y:500,z:-240,ry:.08});
 e.lin('c',{t:'por si acaso',px:142,x:130,y:300,z:-260,ry:.08});e.lin('d',{t:'SE ACABA',f:'cond',px:ajusta('SE ACABA','cond',780),x:128,y:560,z:-300,ry:.08});e.lin('f',{t:'PRONTO',f:'cond',px:ajusta('PRONTO','cond',780),x:128,y:880,z:-300,ry:.08});
 e.f=async k=>{const t=k/FPS,L=e.L;await p.carga(cl(k+10,0,144));mira({z:t*42,x:34-t*15,ry:.008-t*.003},t);
  L.a.anima(junta(ola(t,.02,{d:.42,st:.022})(120),aCamara(t,1.10,{d:.55,z:900,x:-300,y:-120})));L.b.anima(junta(ola(t,.34,{d:.45,st:.03})(178),aCamara(t,1.14,{d:.55,z:1000,x:-260,y:160})));
  L.c.anima(ola(t,3.88,{d:.42,st:.022})(128));const en=(a,st)=>i=>{const u=lin(t,a+i*st,a+.20+i*st);return{o:sm(u*2),y:(1-exO(u))*80,b:(1-u)*18,c:mix(.3,1,u)}};
  const ap=1;L.d.anima(junta(en(4.46,.016),i=>({o:ap})));L.f.anima(en(4.72,.014));
  const os=ss(t,1.06,1.36)*(1-ss(t,3.4,3.7)),q=ss(t,4.5,4.9);e.luz(mix(1.05,.34,os)*mix(1,.74,q),mix(1,.40,os)*mix(1,.95,q));p.fu.rim.value=.72*.6;return[e.render(),{vin:mix(.65,1.05,Math.max(os,q))}]};
 // puertas, con su propio rótulo y una llave desenfocada delante
 const g=S.P=nueva();g.lin('a',{t:'compra la mujer',px:128,x:960,y:140,al:'cen',z:0,kl:0,sombra:0},'delante');g.lin('b',{t:'y los dos',px:128,x:960,y:140,al:'cen',z:0,kl:0,sombra:0},'delante');g.lin('c',{t:'ALQUILADOS',f:'cond',px:ajusta('ALQUILADOS','cond',900),x:960,y:985,al:'cen',z:0,kl:0,sombra:.5},'delante');
 const ll=tarjeta(D.llave(),760,760);g.delante.add(ll);const fondo=pase(`varying vec2 vUv;uniform sampler2D t;void main(){gl_FragColor=texture2D(t,vUv);}`,{t:{value:null}});
 g.f=async k=>{const t=k/FPS-1.12,L=g.L,b=1.12;const rt=puertas(t,{on:[-.06,1.78-b],ca:[2.62-b,2.86-b]});mira({z:t*20},t+3);
  L.a.anima(junta(ola(t+b,1.24,{st:.03,d:.45})(112),apaga(t+b,2.12,.18)));L.b.anima(ola(t+b,2.18,{st:.03,d:.4})(104));L.c.anima(i=>{const u=lin(t+b,2.80+i*.016,3.02+i*.016);return{o:sm(u*2),y:(1-exO(u))*70,b:(1-u)*18,c:mix(.3,1,u)}});
  ll.position.set(mix(-1150,1150,lin(t,-.1,2.7)),-250+70*Math.sin(t*1.6),620);ll.rotation.z=.5*Math.sin(t*1.5+.6);ll.rotation.y=.5*Math.sin(t*1.1);ll.u.blur.value=64;ll.u.op.value=.94;
  ren.setRenderTarget(g.rtF);ren.clear();fondo.u.t.value=rt.texture;fondo.a(g.rtF);ren.setRenderTarget(g.rtF);ren.render(g.delante,cam);return[g.rtF.texture,{vin:.85,glow:.22}]}}
/* ───────── F · Antonio: casados en secreto ───────── */
{const e=S.F=nueva();const p1=new Plano('F1',GEN),p2=new Plano('F2',{cx:930,cy:366,px:.285,py:.40,w:1500});const de={x:250,y:176,z:800};
 e.lin('a',{t:'el abuelo',px:160,x:66,y:280,z:-500,desde:de});e.lin('b',{t:'murió',px:160,x:66,y:440,z:-500,kl:0,desde:de});
 e.lin('c',{t:'lo que estos no sabían',px:98,x:872,y:206,z:-300,kl:2,sombra:0});e.lin('d',{t:'SE HABÍAN',f:'cond',px:ajusta('SE HABÍAN','cond',700),x:884,y:462,z:-300,kl:2,sombra:0});e.lin('f',{t:'CASADO',f:'cond',px:ajusta('CASADO','cond',700),x:884,y:770,z:-300,kl:2,sombra:0});
 e.lin('g',{t:'en secreto',px:186,x:1010,y:948,z:-200,col:'#ff4152',kl:.0,sombra:.8});
 e.f=async k=>{const t=k/FPS,L=e.L,a=k<36;const p=a?p1:p2;e.pon(p);await p.carga(a?Math.max(0,k):cl(k-36,0,67));
  if(a)mira({x:de.x-14+t*16,y:de.y,z:de.z-40+t*34},t);else mira({z:(t-1.5)*52,x:22-(t-1.5)*18},t);
  L.a.anima(junta(ola(t,.60,{st:.018,d:.36})(132),apaga(t,1.10,.2)));L.b.anima(junta(ola(t,.92,{st:.022,d:.30})(132),i=>({c:1.05,o:a?1:0})));
  const on=1,fl=t>1.04?(t<1.10?.35:t<1.15?.9:t<1.20?.2:t<1.24?.5:.10):1;
  if(a){p.pu.foco.value.w=0;p.fu.foco.value.w=0;e.luz(on*Math.max(.16,fl),on*Math.max(.30,fl));p.fu.rim.value=.72*.5;return[e.render(),{vin:.9}]}
  // linterna: recorre la pared y solo existe el texto que ilumina
  const K=[[1.4,.34,.80,.40],[1.72,.62,.82,.56],[2.46,.72,.80,.60],[2.90,.68,.54,.66],[3.30,.70,.46,.74],[3.62,.68,.40,.95],[4.2,.68,.40,1.05]];let j=0;while(j<K.length-2&&t>K[j+1][0])j++;const u=io(lin(t,K[j][0],K[j+1][0]));const [x,y,r]=[1,2,3].map(q=>mix(K[j][q],K[j+1][q],u));
  p.pu.foco.value.set(x+.006*Math.sin(t*5),y+.008*Math.sin(t*4),r,1);p.pu.ambiente.value=.15;p.fu.foco.value.set(x,y,r*1.6,.0);
  L.c.anima(i=>({o:1-ss(t,2.72,2.95)}));L.d.anima(i=>({o:ss(t,2.6,2.7)*(1-.12*ss(t,3.44,3.6))}));L.f.anima(i=>({o:ss(t,2.6,2.7)*(1-.12*ss(t,3.44,3.6))}));L.g.anima(junta(ola(t,3.34,{st:.024,d:.38,dy:.35})(190),i=>({c:1.1})));
  const ab=ss(t,3.40,3.66);e.luz(1.25,mix(.74,.95,ab));p.fu.lado.value.set(.75,1.35);p.fu.rim.value=.72*1.0;mezV(p.pu.tinte.value,[1.62,1.42,1.02],[1.45,1.24,.98],ab);p.pu.sat.value=.34;return[e.render(),{vin:.95,glow:.2}]}}
/* ───────── G · Antonio: 10 en nómina, −30.000 € ───────── */
{const e=S.G=nueva();const p1=new Plano('Ga',{cx:799,cy:494,px:.285,py:.42,w:1760}),p2=new Plano('Gb',{cx:760,cy:480,px:.285,py:.42,w:1560}),p3=new Plano('Gc',{cx:881,cy:377,px:.27,py:.43,w:1290});
 e.lin('a',{t:'me encuentro con',px:108,x:876,y:236,z:-260,ry:-.08});e.lin('b',{t:'10',f:'sans',px:390,x:872,y:590,z:-320,ry:-.08});e.lin('c',{t:'personas',px:114,x:1330,y:452,z:-260,ry:-.08});e.lin('c2',{t:'en nómina',px:114,x:1330,y:580,z:-260,ry:-.08});
 const pe=D.persona(),G=[...Array(10)].map((_,i)=>{const m=tarjeta(pe,62,93,{kl:.25});const kk=(C+300)/C;m.position.set((1022+i*88-960)*kk,(540-745)*kk,-300);m.scale.setScalar(kk);e.detras.add(m);return m});
 e.lin('d',{t:'y con',px:142,x:884,y:270,z:-260,ry:-.08});e.lin('n',{t:'0 €',chars:'0123456789.−',f:'fina',px:196,x:1330,y:545,z:-340,al:'cen',ry:-.08,kl:0});e.lin('h',{t:'cuenta de pérdidas y ganancias',px:74,x:880,y:706,z:-240,ry:-.08});
 const gc=lienzo(1200,620),gr=tarjeta(gc,1180,610);{const kk=(C+430)/C;gr.position.set((1330-960)*kk,(540-520)*kk,-430);gr.scale.setScalar(kk);gr.rotation.y=-.08;e.detras.add(gr)}
 const YS=[.10,.16,.13,.26,.22,.38,.34,.55,.50,.72,.68,.95];
 e.f=async k=>{const t=k/FPS,L=e.L;const p=k<68?p1:k<92?p2:p3;e.pon(p);await p.carga(k<68?Math.max(0,k):k<92?k-68:cl(k-92,0,41));
  if(k<68)mira({z:t*50,x:-28+t*20,ry:-.008+t*.004},t);else mira({z:(t-2.8)*58,x:22-(t-2.8)*16,ry:.006-(t-2.8)*.004},t);
  const s=apaga(t,2.52,.24);L.a.anima(junta(ola(t,.06,{st:.02,d:.42})(88),apaga(t,2.46,.2)));L.b.anima(junta(i=>{const u=lin(t,1.08+i*.05,1.40+i*.05);return{o:sm(u*2),y:(1-exO(u))*110,b:(1-u)*22,c:mix(.3,1,u)}},s));L.c.anima(junta(ola(t,1.34,{st:.024,d:.42})(140),s));L.c2.anima(junta(ola(t,1.82,{st:.024,d:.42})(140),s));
  G.forEach((m,i)=>{const u=lin(t,1.36+i*.09,1.62+i*.09);m.visible=u>0&&t<2.86;m.u.op.value=sm(u*2)*(1-ss(t,2.46+i*.022,2.60+i*.022));m.u.blur.value=(1-u)*14;m.u.luz.value=mix(.3,1,u)+.8*Math.exp(-Math.max(0,t-1.5-i*.09)*9)*(u>.5?1:0);m.u.col.value.set(1,.94,.86)});
  L.d.anima(junta(ola(t,2.62,{st:.03,d:.4})(128),apaga(t,3.94,.25)));const v=Math.round(30000*io(lin(t,3.02,3.74))/500)*500;L.n.pon(v?'−'+(v>=1000?(v/1000|0)+'.'+String(v%1000).padStart(3,'0'):v)+' €':'0 €');
  const cr=1+.06*lin(t,3,4.6),fu=Math.pow(lin(t,4.62,5.20),2.4);L.n.g.scale.setScalar(L.n.k*cr);L.n.anima(junta(i=>({o:ss(t,2.92,3.06),b:12*(1-ss(t,2.92,3.2))+fu*24,c:1.1+.5*Math.exp(-Math.max(0,t-3.72)*5)*(t>3.72?1:0),z:fu*1750,x:fu*(i-3.5)*46,y:fu*-60})));
  L.h.anima(junta(ola(t,3.98,{st:.014,d:.36})(58),apaga(t,4.80,.2)));
  {const u=lin(t,2.98,3.90),g=gc.g;gr.visible=t>2.9;g.clearRect(0,0,1200,620);const n=u*(YS.length-1);g.beginPath();g.moveTo(20,YS[0]*600);for(let i=1;i<=Math.floor(n);i++)g.lineTo(20+i*105,YS[i]*600);const f=n%1,i=Math.floor(n);if(i<YS.length-1)g.lineTo(20+(i+f)*105,mix(YS[i],YS[i+1],f)*600);g.strokeStyle='rgba(255,45,63,.95)';g.lineWidth=11;g.lineJoin='round';g.lineCap='round';g.stroke();gr.tex.needsUpdate=true;gr.u.op.value=.55*(1-ss(t,4.7,5));gr.u.blur.value=5}
  const on=1,ro=ss(t,2.78,3.1);e.luz(on*mix(1.05,.78,ro)*(1+.4*pulso(t,3.72,.03,.14)),on*mix(1,.86,ro));mezV(p.pu.tinte.value,[1,1,1],[1.9,.34,.46],ro);mezV(p.fu.tinte.value,[1,1,1],[1.06,.88,.88],ro);p.fu.lado.value.set(1,mix(1,1.12,ro));p.fu.rim.value=.72*mix(.55,1.0,ro);
  return[e.render(),{vin:mix(.62,1.08,ro),glow:.18}]}}
/* ───────── H · Javier: si no hay foto ───────── */
{const e=S.H=nueva();const p1=conCuadro(new Plano('Ha',{cx:1556,cy:410,px:.70,py:.41,w:1700}),'G1'),p2=conCuadro(new Plano('Hb',{cx:1465,cy:388,px:.70,py:.42,w:1330}),'G2');
 e.lin('a',{t:'si no hay',px:148,x:150,y:330,z:-240,ry:.08});e.lin('b',{t:'FOTO',f:'cond',px:ajusta('FOTO','cond',640),x:146,y:800,z:-300,ry:.08});e.lin('c',{t:'no hay',px:148,x:150,y:330,z:-240,ry:.08,kl:0});e.lin('d',{t:'EVENTO',f:'cond',px:ajusta('EVENTO','cond',700),x:146,y:740,z:-300,ry:.08,kl:0});
 const ta=tarjeta(lienzo(64,8,g=>{g.fillStyle='#ff2d3f';g.fillRect(0,0,64,8)}),1,1);e.detras.add(ta);const v=tarjeta(D.visor(),1600,900);v.position.z=420;e.delante.add(v);
 e.f=async k=>{const t=k/FPS,L=e.L;const p=k<19?p1:p2;e.pon(p);await p.carga(k<19?cl(k+10,0,28):cl(k-19,0,31));mira({z:t*66,x:24-t*18,ry:.006-t*.004},t);
  const fl=pulso(t,.46,.03,.13),en0=1;L.a.anima(junta(ola(t,.04,{st:.02,d:.36})(132),apaga(t,.86,.12)));L.b.anima(junta(i=>({o:ss(t,.44,.47),c:1+1.2*fl}),apaga(t,.90,.12)));L.c.anima(ola(t,.92,{st:.026,d:.38})(132));L.d.anima(i=>{const u=lin(t,1.14+i*.014,1.36+i*.014);return{o:sm(u*2),y:(1-exO(u))*70,b:(1-u)*18,c:mix(.3,1,u)}});
  v.visible=t<.80;v.u.op.value=ss(t,-.1,.1)*(1-ss(t,.6,.78));v.scale.setScalar(1.12-.14*exO(lin(t,-.1,.42)));
  const no=ss(t,1.42,1.56);{const u=exO(lin(t,1.42,1.62)),k2=(C+290)/C,w=770*u;ta.visible=t>1.42;ta.scale.set(Math.max(1,w)*k2,30*k2,1);ta.position.set((112-960+w/2)*k2,(540-628+u*18)*k2,-290);ta.rotation.y=.08;ta.rotation.z=.075;ta.u.luz.value=1.25}e.luz(en0*mix(1.05,.72,no)*(1+1.3*fl),en0*(1+.4*fl));mezV(p.pu.tinte.value,[1,1,1],[1.5,.62,.72],no);p.fu.rim.value=.45;return[e.render(),{vin:mix(.62,1,no),flash:.42*fl,glow:.18}]}}
/* ───────── I · Javier: a mí me pagan ───────── */
{const e=S.I=nueva();const p=conCuadro(new Plano('I',{cx:1690,cy:440,px:.72,py:.42,w:1720}),'G1');e.pon(p);
 e.lin('a',{t:'yo no cobro',px:142,x:120,y:300,z:-260,ry:.08});e.lin('b',{t:'a mí me',px:148,x:120,y:320,z:-260,ry:.08});e.lin('c',{t:'PAGAN',f:'cond',px:ajusta('PAGAN','cond',800),x:116,y:830,z:-320,ry:.08});
 const ra=tarjeta(lienzo(64,8,g=>{g.fillStyle='#ff2d3f';g.fillRect(0,0,64,8)}),1,1);e.detras.add(ra);const B1=billetes(e,8,200,760,480);
 e.f=async k=>{const t=k/FPS,L=e.L;await p.carga(cl(k,0,47));mira({z:t*72,x:26-t*22,ry:.006-t*.005},t);
  L.a.anima(junta(ola(t,.02,{st:.018,d:.34})(124),t>.64?cae(t,.64,{px:140,d:.62}):()=>({})));{const u=exO(lin(t,.40,.60)),k2=(C+250)/C,w=L.a.ancho*u;ra.visible=t>.40&&t<.76;ra.scale.set(Math.max(1,w+20)*k2,13*k2,1);ra.renderOrder=40;ra.position.set((112-960+w/2)*k2,(540-262)*k2,-250);ra.rotation.y=.08;ra.rotation.z=.02;ra.u.op.value=1-ss(t,.64,.74);ra.u.luz.value=1.4}
  L.b.anima(ola(t,.90,{st:.024,d:.34})(132));L.c.anima(i=>{const u=lin(t,1.16+i*.024,1.42+i*.024);return{o:sm(u*2),y:(1-exO(u))*90,b:(1-u)*18,c:mix(.3,1,u)+.3*Math.exp(-Math.max(0,t-1.4)*5)*(u>=1?1:0)}});
  B1.forEach((b,i)=>vuela(b,t,1.06+i*.06,1.35,-980+i*215,-900+i*215,820,-820,18+b.userData.z*.05));
  const on=ss(t,-.02,.12),pa=pulso(t,1.18,.04,.3);e.luz(1.05*(1+.4*pa),1);mezV(p.pu.tinte.value,[1,1,1],[1.30,1.0,.85],ss(t,1.1,1.3));p.fu.rim.value=.72*.6;return[e.render(),{vin:.66,glow:.18}]}}
/* ───────── J · Iván: la mayor mentira ───────── */
{const e=S.J=nueva();const p=new Plano('J',{cx:1130,cy:440,px:.29,py:.42,w:1900});e.pon(p);
 e.lin('a',{t:'¿cuál creéis que es',px:102,x:900,y:152,z:-260,ry:-.06});e.lin('b',{t:'LA MAYOR',f:'cond',px:ajusta('LA MAYOR','cond',860),x:898,y:420,z:-320,ry:-.06});e.lin('c',{t:'MENTIRA',f:'cond',px:ajusta('MENTIRA','cond',860),x:898,y:708,z:-320,ry:-.06,col:'#ff3d4e',kl:.0});
 e.lin('d',{t:'que se le',px:128,x:900,y:206,z:-260,ry:-.06});e.lin('d2',{t:'dice a una',px:128,x:900,y:340,z:-260,ry:-.06});e.lin('d3',{t:'persona',px:128,x:900,y:474,z:-260,ry:-.06});e.lin('f',{t:'que quiere',px:124,x:900,y:260,z:-260,ry:-.06});e.lin('f2',{t:'COMPRAR',f:'cond',px:ajusta('COMPRAR','cond',760),x:900,y:545,z:-300,ry:-.06});e.lin('f3',{t:'una casa',px:128,x:1180,y:718,z:-240,ry:-.06});
 e.lin('g',{t:'en España, ahora',px:102,x:1345,y:500,z:60,al:'cen',ry:-.06,kl:0,sombra:.7},'delante');e.lin('n',{t:'2026',chars:'0123456789',f:'fina',px:300,x:1352,y:792,z:70,al:'cen',ry:-.06,kl:0,sombra:.8},'delante');
 const hc=lienzo(1400,1000),hs=tarjeta(hc,1080,771);{const kk=(C+420)/C;hs.position.set((1352-960)*kk,(540-500)*kk,-420);hs.scale.setScalar(kk);hs.rotation.y=-.06;e.detras.add(hs)}const PT=[[80,950],[80,430],[20,430],[700,40],[1000,212],[1000,110],[1110,110],[1110,275],[1380,430],[1320,430],[1320,950],[80,950]];let LT=0;const LS=PT.slice(1).map((q,i)=>{const d=Math.hypot(q[0]-PT[i][0],q[1]-PT[i][1]);LT+=d;return d});
 e.f=async k=>{const t=k/FPS,L=e.L;await p.carga(cl(k+8,0,174));mira({z:t*27,x:-34+t*11,ry:-.008+t*.0025},t);const en=(a,st=.022,y=80)=>i=>{const u=lin(t,a+i*st,a+.26+i*st);return{o:sm(u*2),y:(1-exO(u))*y,b:(1-u)*18,c:mix(.3,1,u)}};
  L.a.anima(junta(ola(t,.02,{st:.018,d:.36})(92),apaga(t,1.44,.2)));L.b.anima(junta(en(.60),apaga(t,1.46,.22)));L.c.anima(junta(i=>{const h=humo(t,.86,{d:.42,st:.03})(i);return{...h,c:1.12}},i=>{const s=lin(t,1.46+i*.02,1.80+i*.02);return{o:1-sm(s),d:s*.9,y:-30*s}}));
  L.d.anima(junta(ola(t,1.56,{st:.024,d:.4})(108),apaga(t,2.74,.2)));L.d2.anima(junta(ola(t,1.96,{st:.026,d:.4})(108),apaga(t,2.77,.2)));L.d3.anima(junta(ola(t,2.38,{st:.026,d:.4})(108),apaga(t,2.80,.2)));
  L.f.anima(junta(ola(t,2.86,{st:.024,d:.38})(104),apaga(t,4.36,.2)));L.f2.anima(junta(en(3.18),apaga(t,4.38,.2)));L.f3.anima(junta(ola(t,3.54,{st:.034,d:.42})(150),apaga(t,4.40,.2)));
  L.g.anima(junta(ola(t,4.90,{st:.028,d:.42})(92),apaga(t,6.52,.26)));const n=t<5.98?0:Math.round(mix(2007,2026,exO(lin(t,5.86,6.36))));L.n.pon(String(n||2026));L.n.anima(junta(i=>({o:ss(t,5.90,6.04),b:14*(1-ss(t,5.90,6.16))}),apaga(t,6.52,.28)));
  {const u=io(lin(t,3.90,4.90)),g=hc.g;hs.visible=t>3.88&&t<6.8;g.clearRect(0,0,1400,1000);let r=u*LT;g.beginPath();g.moveTo(...PT[0]);for(let i=0;i<LS.length&&r>0;i++){const f=Math.min(1,r/LS[i]);g.lineTo(mix(PT[i][0],PT[i+1][0],f),mix(PT[i][1],PT[i+1][1],f));r-=LS[i]}g.lineWidth=13;g.lineJoin='round';g.lineCap='round';g.strokeStyle='#ffd9a8';g.stroke();hs.tex.needsUpdate=true;hs.u.op.value=1-ss(t,6.50,6.78);hs.u.luz.value=1.1;hs.u.blur.value=1}
  const me=ss(t,.84,1.02)*(1-ss(t,1.5,1.75)),ca=ss(t,3.9,4.7),of=1-ss(t,6.48,6.83),on=ss(t,-.25,.05);e.luz(on*mix(1.02,.60,me)*mix(1,.74,ca)*of*(1+.5*pulso(t,.94,.03,.14)),mix(1,.86,me)*mix(1,.92,ca)*of);mezV(p.pu.tinte.value,[1,1,1],[1.5,.5,.65],me);p.fu.rim.value=.72*.65;return[e.render(),{vin:mix(mix(.62,1.05,me),.9,ca),glow:.18}]}}
/* ───────── Z · cierre: negro y rótulo ───────── */
{const e=S.Z=nueva();const p=new Plano('B',GEN);e.pon(p);p.pared.visible=p.pers.visible=false;const c0={al:'cen',kl:0,sombra:0};
 e.lin('k',{t:'PODCAST #3',f:'sans',px:30,x:968,y:268,z:0,tr:.36,col:'#ff4152',...c0},'delante');e.lin('a',{t:'LA MAYOR',f:'cond',px:ajusta('LA MAYOR MENTIRA','cond',1240),x:642,y:560,z:0,...c0},'delante');e.lin('a2',{t:'MENTIRA',f:'cond',px:ajusta('LA MAYOR MENTIRA','cond',1240),x:1280,y:560,z:0,...c0,col:'#ff3d4e'},'delante');
 e.lin('b',{t:'al comprar una casa',px:132,x:960,y:700,z:0,...c0},'delante');e.lin('c',{t:'con Javier Argentes y Antonio',f:'sans',px:44,x:960,y:838,z:0,tr:.02,...c0},'delante');
 {const an=e.L.a.ancho+e.L.a2.ancho+44,x0=960-an/2;e.L.a.g.position.x=x0+e.L.a.ancho/2-960;e.L.a2.g.position.x=x0+e.L.a.ancho+44+e.L.a2.ancho/2-960}
 e.f=async k=>{const t=k/FPS,L=e.L;await p.carga(0);mira({z:t*26},t);const f=1-ss(t,3.18,3.62),tt=(a0,st=.018)=>i=>{const q=lin(t,a0+i*st,a0+.34+i*st);return{o:sm(q*2)*f,b:(1-q)*18,y:(1-exO(q))*40,c:mix(.2,1,q)}};
  L.a.anima(tt(.16));L.a2.anima(tt(.34));L.b.anima(junta(ola(t,.62,{st:.018,d:.45})(100),i=>({o:f})));L.k.anima(junta(ola(t,1.05,{st:.012,d:.4,dy:.3})(30),i=>({o:f})));L.c.anima(junta(ola(t,1.15,{st:.010,d:.4,dy:.3})(44),i=>({o:f})));
  return[e.render(),{vin:0,glow:.10,grano:.012}]}}
/* ───────── línea de tiempo ───────── */
const TR=[ // {a,b: escenas, i: fotograma, n: duración, modo}
 {i:219,n:10,a:'B',b:'C',modo:1,sem:2,q:[1,0,0,0]},{i:385,n:9,a:'D',b:'E',modo:2},{i:482,n:14,a:'P',b:'E',modo:3,sem:4,q:[.64,.55,0,0]},{i:827,n:10,a:'I',b:'J',modo:1,sem:7,q:[-1,0,0,0]},{i:423,n:5,a:'E',b:'P',modo:4}];
const quien=g=>{if(g>=428&&g<482)return'P';let r='A';for(const k in F0)if(g>=F0[k])r=k;return r};const local=(s,g)=>g-F0[s==='P'?'E':s];
window.DUR=DUR_F/FPS;
const mezO=(a,b,u)=>{const r={};for(const k of new Set([...Object.keys(a),...Object.keys(b)])){const d={vin:.8,glow:.16,niebla:0,flash:0,nc:[.46,.2,.24]}[k];const x=a[k]??d,y=b[k]??d;r[k]=Array.isArray(x)?x.map((v,i)=>mix(v,y[i],u)):mix(x,y,u)}return r};
window.cuadro=async g=>{const tr=TR.find(x=>g>=x.i&&g<x.i+x.n);let A,B,o;
 if(tr){const p=(g-tr.i+.5)/tr.n;[A,o]=await S[tr.a].f(local(tr.a,g));let q=tr.q||[.5,.5,0,0];if(tr.modo===2){const h=S.D.hueco();q=[h[0],h[1],.040,Math.log(2.1/.040)]}
  const[B1,o2]=await S[tr.b].f(local(tr.b,g));B=B1;o={...mezO(o,o2,sm(p)),modo:tr.modo,p,sem:tr.sem||1,q}}
 else{const s=quien(g);[A,o]=await S[s].f(local(s,g))}
 acaba(A,B,{...o,t:g/FPS});limpia()};
const out=document.createElement('canvas');const ox=out.getContext('2d');
window.captura=async(t,s=1,q=.95)=>{await window.cuadro(Math.round(t*FPS));out.width=W*s;out.height=H*s;ox.drawImage(ren.domElement,0,0,W*s,H*s);return out.toDataURL('image/jpeg',q).split(',')[1]};
window.listo=true;
