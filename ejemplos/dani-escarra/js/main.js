// Intro de «Que no se me note», episodio 1 (Dani Escarrà con Miguel Ángel Marín). Su pared de ladrillo hace de club de comedia. Una escena por frase; t = segundos desde el inicio de la frase.
import {T,W,H,FPS,C,cl,mix,lin,sm,ss,exO,cuO,cuI,io,atras,rnd,pulso,ren,cam,Plano,Linea,Escena,mira,acaba,limpia,ola,junta,apaga,cae,humo,tarjeta,lienzo,ajusta,proyecta,nuevoRT} from './motor.js';
import * as O from './cosas.js';
const {AMA,ROJ,CR,TIN,ROS}=O;
const TI=await(await fetch('render/tiempos.json')).json(),F0={},LEN={};for(const x of TI){F0[x.id]=x.f0;LEN[x.id]=x.n}const FIN=TI.at(-1).f0+TI.at(-1).n;F0.Z=FIN;const GOLPE=8,DUR_F=FIN+GOLPE+158;
await Promise.all(["100px 'SignPainter'","700 40px 'Bodoni 72'","italic 500 40px 'Bodoni 72'","40px 'HelveticaNeue-CondensedBlack'","800 40px Inter","300 40px 'Helvetica Neue'"].map(f=>document.fonts.load(f,'aé€'))).catch(()=>0);
const pp=(k,n)=>{if(n<2)return 0;const m=2*(n-1);k=((k%m)+m)%m;return k<n?k:m-k},mezV=(v,a,b,u)=>v.set(mix(a[0],b[0],u),mix(a[1],b[1],u),mix(a[2],b[2],u));
const N_={A1:40,A2:38,A3:103,B1:133,B2:52,B3:39,H1:107,H2:143,D:171,F1:148,F2:165,E1:45,E2:100,E3:85,I1:26,I2:74,J1:98,J2:52,J3:73,J4:39,Z:1};
const S={};
const nueva=()=>{const e=new Escena();e.L={};e.lin=(k,o,capa='detras',ro=6)=>{const l=new Linea(o);e[capa].add(l.g);l.g.traverse(m=>m.renderOrder=ro);return e.L[k]=l};e.pon=p=>{e.pared.clear();e.pers.clear();e.pared.add(p.pared);if(p.extra)for(const x of p.extra)e.pers.add(x);e.pers.add(p.pers);e.P=p};
 e.va=async(p,k)=>{e.pon(p);await p.carga(pp(k,N_[p.id]))};e.obj=(o,capa='detras',z,ro)=>{e[capa].add(o);if(z!==undefined)sit(o,960,540,z);if(ro!==undefined)o.renderOrder=ro;return o};
 // luz de sala: l = pared, f = personas, foco {x,y,r,k (0-1),amb,col}
 e.luz=(l,f=1,q=null,tin=[1,1,1],desf=2.2)=>{const u=e.P.pu;u.luz.value=l;e.P.fu.luz.value=f;u.tinte.value.set(...tin);u.desf.value=desf;if(q){u.foco.value.set(q.x,q.y,q.r,q.k??1);u.ambiente.value=q.amb??.12;u.ftin.value.set(...(q.col||[1,.95,.86]))}else u.foco.value.w=0};return e};
const sit=(o,x,y,z,s=1)=>{const k=(C-z)/C;o.position.set((x-W/2)*k,(H/2-y)*k,z);o.scale.setScalar(k*s);return o};
const en=(t,a,{st=.022,y=80,d=.24}={})=>i=>{const u=lin(t,a+i*st,a+d+i*st);return{o:sm(u*2.4),y:(1-exO(u))*y,b:(1-u)*18,c:mix(.45,1,u)}};
const sIn=(t,a,px,o={})=>ola(t,a,{d:.40,st:.018,...o})(px);
const X=(t,f,a,d=.15)=>junta(f,apaga(t,a,d));
const pinta=(t,a,st=.02,d=.14)=>i=>{const u=lin(t,a+i*st,a+d+i*st);return{o:sm(u),s:mix(1.06,1,exO(u)),b:(1-u)*5}};   // letra que se pinta en la pared
const tiembla=(t,k=1)=>i=>{const n=Math.floor(t*15),a=q=>(rnd(i*13.7+n*3.1+q)-.5)*2;return{x:a(1)*5*k,y:a(2)*7*k,rz:a(3)*.030*k}};
const nada=()=>({o:0});
const cond=(t,w,f='cond')=>({t,f,px:ajusta(t,f,w)});
const pl=(id,x0,y0,w=1800)=>new Plano(id,{cx:x0,cy:y0,px:0,py:0,w});
const IZ={z:-240,ry:.06},DE={z:-240,ry:-.06},CE={z:-330,al:'cen'},TX={kl:0};   // texto dentro de la sala: izquierda, derecha, centro
/* ───────── A · no es miedo escénico, es que estás nervioso ───────── */
{const e=S.A=nueva();const p1=pl('A1',50,10),p2=pl('A2',30,16,1850),p3=pl('A3',60,20);
 const ti={modo:'tinta',z:-616,sombra:0,col:TIN};e.lin('a',{t:'no es',f:'ital',px:128,x:150,y:270,...ti});e.lin('b',{...cond('MIEDO',520),x:146,y:486,...ti});e.lin('c',{...cond('ESCÉNICO',520),x:146,y:648,...ti});const br=O.brocha(900,250,[.82,.02,.03],3);e.obj(br,'detras',-614,7);
 e.lin('d',{t:'es que estás',px:96,x:960,y:214,...CE,...TX});e.lin('n',{...cond('NERVIOSO',860),x:960,y:492,...CE,col:AMA,...TX});
 e.lin('f',{t:'¿también tuviste',px:104,x:96,y:196,...IZ,...TX});e.lin('g',{...cond('MIEDO ESCÉNICO',900),x:92,y:372,...IZ,...TX});e.lin('h',{t:'cuando te sacaste',px:104,x:96,y:512,...IZ,...TX});
 const ca=O.carnet(),el=O.ele();e.obj(ca,'detras',-200,8);e.obj(el,'detras',-160,9);
 e.f=async k=>{const t=k/FPS,L=e.L,q=k<37?1:k<75?2:3;for(const n of['a','b','c'])L[n].g.visible=q===1;for(const n of['d','n'])L[n].g.visible=q===2;for(const n of['f','g','h'])L[n].g.visible=q===3;br.visible=q===1&&t>.79;ca.visible=el.visible=false;
  if(q===1){await e.va(p1,k+3);mira({z:t*70,x:-10+t*16,y:0},t);e.luz(.98,.93,null,[1,1,1],.5);
   L.a.anima(pinta(t,-.06,.02));L.b.anima(pinta(t,.10,.028));L.c.anima(pinta(t,.36,.024));sit(br,410,452,-614,.80);br.rotation.z=.46;br.u.p.value=io(lin(t,.80,1.06));return[e.render(),{vin:.42,glow:.06}]}
  if(q===2){await e.va(p2,k-37);const z=t-1.233;mira({z:20+z*70,x:0,y:4},t);const ap=ss(z,0,.10);e.luz(mix(.8,.62,ap),mix(1,.98,ap),{x:.5,y:.60,r:.95,k:ap,amb:.10});
   L.d.anima(sIn(t,1.20,96,{d:.24,st:.010}));L.n.anima(junta(en(t,1.46,{st:.014,d:.16}),tiembla(t,1.15)));return[e.render(),{vin:.66,glow:.18}]}
  await e.va(p3,k-74);const z=t-2.5;mira({z:z*34,x:24-z*12,ry:.006-z*.002},t);e.luz(.66,1,{x:.74,y:.62,r:.78,k:1,amb:.17});
  L.f.anima(X(t,sIn(t,2.52,104,{st:.011,d:.30}),4.66,.12));L.g.anima(X(t,en(t,3.20,{st:.014}),4.70,.12));L.h.anima(X(t,sIn(t,3.90,104,{st:.012,d:.30}),4.72,.12));
  const u=lin(t,4.66,5.02),v=lin(t,5.02,5.34);ca.visible=t>4.66;el.visible=t>5.02;const c=exO(u);sit(ca,mix(330,446,c),mix(-420,410,c),-200,.88);ca.rotation.set(.9*(1-c),.10-.05*Math.sin(t*2),mix(-.5,-.075,c)+.012*Math.sin(t*3));const c2=atras(v,1.8);sit(el,756,640,-160,.94*Math.max(.01,c2));el.rotation.set(0,-.10,.10+.4*(1-exO(v)));el.u.op.value=cl(v*3);
  return[e.render(),{vin:.60,glow:.16}]}}
/* ───────── B · el corazón, hoy en día ───────── */
{const e=S.B=nueva();const p1=pl('B1',50,30),p2=pl('B2',60,24),p3=pl('B3',30,16,1850);const la=O.latido();e.obj(la,'detras',-560,2);
 e.lin('a',{t:'¿te ha pasado',px:112,x:930,y:196,...DE,...TX});e.lin('b',{t:'ponerte',px:112,x:930,y:318,...DE,...TX});e.lin('c',{...cond('EL CORAZÓN',850),x:926,y:532,...DE,col:ROJ,...TX});e.lin('d',{t:'hoy en día aún?',px:112,x:930,y:656,...DE,...TX});
 e.lin('f',{t:'y ahora',px:136,x:100,y:170,...IZ,...TX});e.lin('g',{...cond('MÁS',760),x:94,y:752,...IZ,col:ROJ,...TX});e.lin('h',{t:'que las',px:112,x:960,y:246,...CE,...TX});e.lin('i',{...cond('PRIMERAS VECES',860),x:960,y:420,...CE,...TX});
 const F1=1.35,F2=2.6,TM=4.1,fase=t=>t<TM?t*F1:TM*F1+(t-TM)*F2+0*(t-TM);
 e.f=async k=>{const t=k/FPS,L=e.L,q=k<104?1:k<154?2:3;for(const n of['a','b','c','d'])L[n].g.visible=q===1;for(const n of['f','g'])L[n].g.visible=q===2;for(const n of['h','i'])L[n].g.visible=q===3;
  await e.va(q===1?p1:q===2?p2:p3,q===1?(k<26?k+13:k+25):q===2?k-102:k-154);const salto=q===1&&k>=26?46:0;
  mira(q===1?{z:salto+t*30,x:-22+t*8,ry:-.006+t*.002}:q===2?{z:(t-3.47)*60,x:22,ry:.006}:{z:16+(t-5.13)*70,x:0,y:4},t);
  // latido: la onda recorre la pared; con cada golpe la sala se enciende en rojo
  const z=fase(t),b=Math.exp(-Math.pow(((z%1)-.46)/.10,2)),on=ss(t,.9,1.5);la.visible=t>.7;la.dib(x=>fase(t)-(1-x)*3.1,cl(lin(t,.7,1.7)),'#ff3527');sit(la,960,q===3?700:820,-560,.99);la.u.op.value=.95;la.u.luz.value=.85+.6*b;
  const ro=on*(.35+.65*b);e.luz(.66*(1+.35*b*on),1,{x:q===1?.28:q===2?.72:.5,y:.58,r:q===3?.95:.76,k:1,amb:.13+.10*b*on,col:[1,mix(.95,.55,ro),mix(.86,.45,ro)]},[1,mix(1,.62,ro),mix(1,.58,ro)]);e.P.fu.tinte.value.set(1,1-.05*ro,1-.07*ro);
  L.a.anima(X(t,sIn(t,-.02,112,{st:.012,d:.30}),9));L.b.anima(sIn(t,.50,112,{d:.30}));L.c.g.scale.setScalar(L.c.k*(1+.035*b*on));L.c.anima(junta(en(t,1.22,{st:.018}),i=>({c:1+.5*b})));L.d.anima(sIn(t,1.76,112,{st:.012,d:.30}));
  L.f.anima(sIn(t,3.62,136,{d:.32}));L.g.g.scale.setScalar(L.g.k*(1+.05*b));L.g.anima(junta(en(t,4.10,{st:.04,y:120}),i=>({c:1.02+.5*pulso(t,4.24,.03,.16)})));L.h.anima(sIn(t,5.02,112,{d:.24}));L.i.anima(en(t,5.08,{st:.010,d:.18}));
  return[e.render(),{vin:.66,glow:.20}]}}
/* ───────── H · cuando miras al público ───────── */
{const e=S.H=nueva();const p1=pl('H1',50,40),p2=pl('H2',24,14,1872);
 e.lin('a',{t:'cuando tú miras',px:116,x:96,y:196,...IZ,...TX});e.lin('b',{...cond('EL PÚBLICO',900),x:92,y:440,...IZ,col:AMA,...TX});e.lin('c',{t:'te das cuenta',px:116,x:96,y:576,...IZ,...TX});
 const M={z:-330,al:'cen',x:905,...TX};e.lin('d',{t:'el que no viene con una',px:58,y:128,...M});e.lin('f',{...cond('PENA',560),y:440,...M,col:'#dbe9ff'});e.lin('g',{t:'viene con una',px:84,y:138,...M});e.lin('h',{...cond('DESGRACIA',610),y:336,...M});e.lin('i',{t:'y el que no,',px:80,y:120,...M});e.lin('j',{t:'con ganas de',px:92,y:226,...M});e.lin('l',{...cond('MACHACARTE',620),y:420,...M});
 const llu=O.lluvia(2500,1500);e.obj(llu,'detras',-420,5);llu.scale.setScalar(1);const gr=[0,1].map(i=>{const a=O.grieta(i*13+3);e.obj(a,'detras',-600,2);return a});
 const G=[...Array(9)].map((_,i)=>{const at=i<5,o=O.espectador(i+1,at?7:15);e.obj(o,'delante',at?170:420,at?10:12);return o});const IM=[6.16,6.38,6.60];
 e.f=async k=>{const t=k/FPS,L=e.L,q=k<87?1:2;for(const n of['a','b','c'])L[n].g.visible=q===1;for(const n of['d','f','g','h','i','j','l'])L[n].g.visible=q===2;
  await e.va(q===1?p1:p2,q===1?(k<59?k+10:k+20):k-87);const salto=q===1&&k>=59?44:0,gol=IM.reduce((s,m)=>s+(t>m?Math.exp(-(t-m)*12):0),0);
  mira(q===1?{z:salto+t*24,x:22-t*7,ry:.006-t*.002}:{z:(t-2.9)*15+gol*16,x:gol*9*Math.sin(t*83),y:4+gol*9*Math.sin(t*71)},t);
  // al decir «público» se apaga la sala, queda el foco y aparece la gente · pena: luz fría y lluvia · desgracia: relámpago · machacarte: rojo y grietas
  const ap=ss(t,.92,1.10),su=exO(lin(t,.96,1.8)),fr=q===2?ss(t,3.5,3.9)*(1-ss(t,5.22,5.45)):0,ra=t>4.60?Math.max(Math.exp(-(t-4.60)*9),t>4.82?.85*Math.exp(-(t-4.82)*7):0):0,ro=ss(t,5.95,6.2);
  const mz=(a,b,c)=>mix(mix(a,b,fr),c,ro);
  e.luz(q===1?mix(.72,.80,ap):mix(.72,.58,fr)+.7*ra,q===1?1:mz(1,.86,.98)+.25*ra,{x:q===1?.75:.48,y:q===1?.60:.72,r:q===1?mix(.95,.62,ap):.76,k:1,amb:(q===1?mix(.30,.06,ap):.09)+.45*ra,col:q===1?[1,.93,.80]:[mz(1,.56,1),mz(.93,.72,.42),mz(.80,1.04,.34)]});e.P.fu.tinte.value.set(q===1?1:mz(1,.88,1.02),q===1?1:mz(1,.95,.90),q===1?1:mz(1,1.06,.86));
  L.a.anima(sIn(t,.10,116,{st:.012,d:.32}));L.b.anima(junta(en(t,.88,{st:.018}),i=>({c:1.02+.4*pulso(t,1.10,.03,.18)})));L.c.anima(sIn(t,2.08,116,{st:.013,d:.32}));
  L.d.anima(X(t,sIn(t,2.94,58,{st:.008,d:.28}),4.10,.10));L.f.anima(X(t,junta(en(t,3.82,{st:.03,d:.30}),i=>({y:26*Math.pow(Math.max(0,t-3.95-i*.03),1.3)*(1+i*.35),rz:-.05*Math.max(0,t-4)*i})),4.14,.10));
  L.g.anima(X(t,sIn(t,4.18,84,{st:.012,d:.26}),5.24,.10));L.h.anima(X(t,junta(en(t,4.58,{st:.010,d:.14}),i=>({c:1+.6*ra,rz:(rnd(i*5+2)-.5)*.16*ss(t,4.8,4.9),y:(rnd(i*9+1)-.5)*30*ss(t,4.8,4.9)})),5.28,.10));
  L.i.anima(sIn(t,5.34,80,{st:.012,d:.28}));L.j.anima(sIn(t,5.68,92,{st:.012,d:.28}));L.l.anima(i=>{const s=Math.min(2,Math.floor(i/3.4)),u=lin(t,IM[s]-.06,IM[s]+.02);return{o:u>0?1:0,z:(1-exO(u))*420,b:(1-u)*14,c:1.02+.5*Math.exp(-Math.max(0,t-IM[s])*10),x:gol*5*Math.sin(i*3+t*70),y:gol*6*Math.sin(i*2+t*60)}});
  llu.visible=fr>.01;llu.u.t.value=t;llu.u.op.value=fr*mix(.55,.95,ss(t,4.3,4.6))+ra*.5;
  gr.forEach((o,i)=>{const a=IM[i*2];o.visible=q===2&&t>a;sit(o,i?1040:740,i?470:330,-600,(i?.86:1.02)*(.72+.28*exO(lin(t,a,a+.10))));o.rotation.z=i*1.3});
  G.forEach((o,i)=>{const at=i<5,n=at?i:i-5,x=at?130+n*418+rnd(i)*60:-10+n*640+rnd(i*3)*80,y=(at?(n===2?1000:1064):1130)+(1-su)*(420+80*rnd(i))+8*Math.sin(t*(1.4+rnd(i))+i*2);sit(o,at&&n===2?985:x,y,at?170:420,at?(n===2?.86:.66):1.0);o.rotation.z=.025*Math.sin(t*1.2+i);o.visible=su>0;o.u.luz.value=1+1.6*ra});
  return[e.render(),{vin:q===1?mix(.55,.7,ap):.66,glow:.18,flash:.20*ra}]}}
/* ───────── D · qué bueno soy / no valgo una… ───────── */
{const e=S.D=nueva();const p=pl('D',50,30);const ry=O.rayos(2600,1500);e.obj(ry,'detras',-540,1);ry.scale.setScalar(1);const ll=[0,1,2,3,4].map(i=>{const a=O.estrella(1);e.obj(a,'detras',-230,9);return a}),va=[0,1,2,3,4].map(i=>{const a=O.estrella(0);e.obj(a,'detras',-236,8);return a});const bo=O.borron(520,170);e.obj(bo,'detras',-226,10);
 e.lin('a',{t:'un día es',px:116,x:96,y:196,...IZ,...TX});e.lin('b',{...cond('MADRE MÍA, TÍO,',860),x:92,y:352,...IZ,...TX});e.lin('c',{...cond('QUÉ BUENO SOY',960),x:92,y:576,...IZ,col:AMA,...TX});
 e.lin('d',{t:'y el día siguiente es que',px:92,x:96,y:206,...IZ,...TX,col:'#cfd3dc'});e.lin('f',{...cond('NO VALGO',800),x:92,y:516,...IZ,...TX,col:'#e9ebf0'});e.lin('g',{t:'una mierda',px:128,x:112,y:900,...IZ,...TX,col:'#cfd3dc'});
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k+12);const cae_=t>2.36?Math.exp(-(t-2.36)*5):0,fr=ss(t,2.30,2.62),fin_=ss(t,3.6,4.4);mira({z:t*20,x:22-t*6,ry:.006-t*.0015},t);
  const or=ss(t,.10,1.2)*(1-fr);e.luz(mix(mix(.80,.92,or),mix(.50,.34,fin_),fr),mix(1.02,mix(.90,.78,fin_),fr),{x:.74,y:.60,r:mix(.95,.52,fr),k:mix(.65,1,fr),amb:mix(.30,.07,fr),col:fr>.5?[.74,.86,1]:[1,.90,.66]},[mix(1,.80,fr),mix(mix(1,.90,or),.92,fr),mix(mix(1,.66,or),1.06,fr)]);mezV(p.fu.tinte.value,[1,1,1],[.84,.93,1.04],fr);
  ry.u.t.value=t;ry.u.op.value=.55*or;L.a.anima(X(t,sIn(t,-.10,116,{d:.30}),2.26,.12));L.b.anima(X(t,en(t,.58,{st:.014}),2.28,.12));L.c.anima(X(t,junta(en(t,1.60,{st:.014}),i=>({c:1.05+.6*pulso(t,1.86,.04,.2)})),2.30,.14));
  L.d.anima(sIn(t,2.50,92,{st:.012,d:.36}));L.f.anima(junta(en(t,4.26,{st:.022}),i=>({y:3*Math.sin(t*2+i)})));L.g.anima(junta(sIn(t,4.58,128,{st:.010,d:.22}),(i,n)=>({o:1-ss(lin(t,4.84,5.12),i/n-.02,i/n+.10)})));bo.visible=t>4.84;sit(bo,408,866,-226,1.02);bo.rotation.y=.06;bo.u.p.value=io(lin(t,4.84,5.12));
  ll.forEach((o,i)=>{const u=lin(t,1.62+i*.10,1.86+i*.10),x=176+i*172,y0=716,T0=3.02+(4-i)*.24,f=Math.max(0,t-T0);o.visible=u>0&&f<.9;const s=atras(u,2);sit(o,x+(rnd(i*7)-.5)*120*f,y0+1500*f*f-120*f,-230+200*f,.88*Math.max(.01,s)*(1+.05*Math.sin(t*6+i)));o.rotation.z=(1-exO(u))*1.4+(rnd(i*5)-.5)*7*f;o.u.op.value=1-ss(f,.45,.75);o.u.luz.value=1.05+.25*Math.sin(t*9+i*1.3)});
  va.forEach((o,i)=>{const T0=3.02+(4-i)*.24;o.visible=t>T0;sit(o,176+i*172,716,-236,.88);o.u.op.value=ss(t,T0,T0+.12)*.9});
  return[e.render(),{vin:mix(.50,.82,fr),glow:mix(.24,.14,fr)}]}}
/* ───────── F · Nuri ───────── */
{const e=S.F=nueva();const p1=pl('F1',60,14),p2=pl('F2',50,16);const ne=O.neon(),ha=O.halo(2000,1300,[1,.18,.42]),hb=O.halo(900,900,[1,.62,.12]);e.obj(hb,'detras',-600,1);e.obj(ha,'detras',-600,1);e.obj(ne,'detras',-560,4);
 e.lin('a',{t:'le dije:',px:100,x:96,y:176,...IZ,...TX});e.lin('b',{t:'¿te imaginas, Nuri,',px:104,x:96,y:300,...IZ,...TX});e.lin('c',{t:'que me ganara la vida como',px:76,x:96,y:404,...IZ,...TX});
 e.lin('d',{t:'y me dice:',px:112,x:150,y:300,...IZ,...TX});e.lin('f',{t:'si eso llega',px:88,x:1412,y:176,...DE,...TX});e.lin('f2',{t:'a pasar',px:88,x:1412,y:276,...DE,...TX});e.lin('g',{t:'algún día',px:108,x:1412,y:392,...DE,...TX});e.lin('h',{...cond('NO ESTAREMOS',510),x:1338,y:216,...DE,...TX});e.lin('i',{...cond('JUNTOS',510),x:1338,y:440,...DE,...TX,col:ROS});
 e.lin('j',{t:'(25 años después,',f:'rot',px:86,x:1346,y:548,...DE,...TX,col:AMA,rz:.03});e.lin('j2',{t:'siguen juntos)',f:'rot',px:86,x:1376,y:634,...DE,...TX,col:AMA,rz:.03});
 const chis=(t,a,s)=>t<a?0:t<a+.42?(rnd(Math.floor(t*30)*3.3+s)>.45?1:.12):.93+.07*Math.sin(t*37+s);
 e.f=async k=>{const t=k/FPS,L=e.L,q=k<125?1:2;for(const n of['a','b','c'])L[n].g.visible=q===1;for(const n of['d','f','f2','g','h','i','j','j2'])L[n].g.visible=q===2;await e.va(q===1?p1:p2,q===1?k+10:k-124);
  mira(q===1?{z:t*28,x:22-t*7,ry:.006-t*.002}:{z:(t-4.17)*9,x:4},t);
  const mi=q===1?chis(t,.90,1):0;const le=[...Array(ne.n)].map((_,i)=>q===1?(t>3.02+i*.05?(t<3.02+i*.05+.22?(rnd(Math.floor(t*30)*7+i*5)>.4?1:.1):1):0):0),su=le.reduce((a,b)=>a+b,0)/ne.n;
  ne.visible=hb.visible=ha.visible=q===1;if(q===1){ne.dib(mi,le);sit(ne,510,650,-560,.84);hb.u.op.value=.34*mi;sit(hb,170,650,-600,1);ha.u.op.value=.62*su;sit(ha,590,650,-600,1)}
  L.a.anima(sIn(t,.04,100,{d:.30}));L.b.anima(sIn(t,.72,104,{st:.013,d:.32}));L.c.anima(sIn(t,1.78,76,{st:.014,d:.32}));
  if(q===1){e.luz(.62,1,{x:.76,y:.60,r:.62,k:1,amb:.10,col:[1,.92,.82]});p1.fu.tinte.value.set(1,1-.05*su,1-.02*su)}else{const ap=ss(t,6.95,7.25)*(1-ss(t,8.35,8.7));e.luz(.60,.86,{x:mix(.5,.36,ss(t,4.6,5.4)),y:.58,r:.85,k:1,amb:mix(.13,.06,ap),col:[mix(1,.86,ap),mix(.93,.90,ap),mix(.84,1,ap)]},[1,1,1],2.6)}
  L.d.anima(X(t,sIn(t,4.24,112,{d:.30}),4.86,.12));L.f.anima(X(t,sIn(t,4.92,88,{st:.016,d:.32}),6.84,.12));L.f2.anima(X(t,sIn(t,5.66,88,{st:.018,d:.32}),6.87,.12));L.g.anima(X(t,sIn(t,6.14,108,{st:.018,d:.32}),6.90,.12));L.h.anima(en(t,6.98,{st:.018}));
  const pa=exO(lin(t,8.24,8.62)),jn=pa*(1-io(lin(t,8.74,9.02)));L.i.anima(junta(en(t,7.80,{st:.02}),i=>({x:(i<3?-1:1)*46*jn,rz:(i<3?.10:-.10)*jn,y:(i<3?1:-1)*10*jn+(i<3?-1:1)*(Math.abs(i-2.5)-.5)*26*.6*jn*0,c:1.04})));
  const es=a0=>i=>{const u=lin(t,a0+i*.014,a0+.16+i*.014);return{o:sm(u),x:(1-u)*8}};L.j.anima(es(8.46));L.j2.anima(es(8.66));
  return[e.render(),{vin:.70,glow:.26}]};
 e.hueco=()=>proyecta(e.L.i.L[4])}
/* ───────── E · la risa es como la fiebre ───────── */
{const e=S.E=nueva();const p1=pl('E1',0,26),p2=pl('E2',0,26),p3=pl('E3',30,16,1850);const te=O.termo();e.obj(te,'detras',-220,8);const ti={modo:'tinta',z:-616,sombra:0,col:TIN};
 e.lin('a',{t:'¿tú sabes',px:104,x:672,y:216,...ti});e.lin('b',{t:'qué es',px:104,x:672,y:330,...ti});e.lin('c',{...cond('LA RISA?',428),x:668,y:516,...ti,col:'#b3121a'});
 e.lin('d',{t:'es como',px:104,x:672,y:216,...ti});e.lin('f',{t:'si fuera',px:104,x:672,y:330,...ti});e.lin('g',{...cond('LA FIEBRE',428),x:668,y:502,...ti,col:'#b3121a'});e.lin('h',{t:'es un',px:104,x:672,y:330,...ti});e.lin('i',{...cond('SÍNTOMA',428),x:668,y:548,...ti});
 e.lin('j',{t:'¿síntoma de?',f:'ital',px:112,x:118,y:176,...ti});e.lin('l',{t:'de que algo',px:82,x:1286,y:108,...ti});e.lin('m',{...cond('ESTÁ PASANDO',540),x:1282,y:234,...ti,col:'#b3121a'});
 e.f=async k=>{const t=k/FPS,L=e.L,q=k<39?1:k<137?2:3;for(const n of['a','b','c'])L[n].g.visible=q===1;for(const n of['d','f','g','h','i'])L[n].g.visible=q===2;for(const n of['j','l','m'])L[n].g.visible=q===3;
  await e.va(q===1?p1:q===2?p2:p3,q===1?k+5:q===2?k-37:k<164?k-133:k-119);const s3=k>=164?34:0;mira(q===1?{z:t*40,x:10-t*8}:q===2?{z:14+(t-1.3)*18,x:8-(t-1.3)*6}:{z:16+s3+(t-4.57)*24,x:s3*.8,y:2},t);
  const fi=q===2?ss(t,2.9,4.0):0;te.visible=q===2;if(q===2){const u=exO(lin(t,1.36,1.80)),v=lin(t,2.60,3.95);te.dib(mix(.06,1,io(v)),t);sit(te,322+(v>.75?4*Math.sin(t*70)*ss(v,.75,1):0),mix(1700,556,u),-220,.98);te.rotation.z=.06-.02*Math.sin(t*2);te.rotation.y=.10}
  const pa=q===3&&t>5.90&&t<6.42?(Math.floor((t-5.90)*15)%2===0?.34:1):1;e.luz(.98*pa,mix(1,.90,(1-pa)/.66),q===2?{x:.70,y:.62,r:1.02,k:ss(t,1.30,1.60)*.96,amb:.13,col:[1,1,1]}:null,[1,mix(1,.80,fi),mix(1,.73,fi)],.5);e.P.fu.tinte.value.set(1,mix(1,.95,fi),mix(1,.92,fi));
  L.a.anima(pinta(t,-.12,.012));L.b.anima(pinta(t,.36,.014));L.c.anima(pinta(t,.60,.02));L.d.anima(X(t,pinta(t,1.40,.014),3.50,.08));L.f.anima(X(t,pinta(t,2.52,.014),3.50,.08));L.g.anima(X(t,junta(pinta(t,3.02,.018),i=>({s:1+.03*fi*Math.sin(t*9)})),3.52,.08));L.h.anima(pinta(t,3.56,.012,.10));L.i.anima(pinta(t,3.76,.020,.12));
  L.j.anima(pinta(t,4.52,.018));L.l.anima(pinta(t,5.24,.018));L.m.anima(pinta(t,5.80,.020));
  return[e.render(),{vin:q===2?mix(.42,.56,fi):.44,glow:.06}]}}
/* ───────── I · como estés pendiente de ti, ya no eres tú ───────── */
{const e=S.I=nueva();const p1=pl('I1',60,30),p2=pl('I2',50,30);const mc=O.marco();e.obj(mc,'delante',60,20);
 e.lin('a',{t:'es así: como estés',px:100,x:96,y:200,...IZ,...TX});e.lin('b',{...cond('PENDIENTE DE TI',900),x:92,y:382,...IZ,...TX});e.lin('c',{t:'ya no eres',px:140,x:96,y:540,...IZ,...TX});e.lin('d',{t:'TÚ',f:'cond',px:246,x:96,y:900,...IZ,...TX,col:AMA});
 e.f=async k=>{const t=k/FPS,L=e.L,q=k<18?1:2,p=q===1?p1:p2;await e.va(p,q===1?k+8:k-18);mira({z:t*34,x:22-t*9,ry:.006-t*.002},t);e.luz(.60,1,{x:.74,y:.60,r:.66,k:1,amb:.12});
  L.a.anima(sIn(t,-.06,100,{st:.012,d:.30}));L.b.anima(en(t,1.02,{st:.012}));L.c.anima(sIn(t,1.84,140,{st:.014,d:.30}));L.d.anima(junta(en(t,2.32,{st:.04,y:120}),i=>({c:1.05+.5*pulso(t,2.46,.03,.18)})));
  const u=exO(lin(t,1.02,1.36)),re=t>1.30;mc.visible=t>1.0;mc.dib(1-u,re&&Math.floor(t*2.6)%2===0);sit(mc,1412,430,60,mix(1.5,.80,u));mc.u.op.value=ss(t,1.02,1.14);
  const s=ss(t,2.02,2.34),ro=[[1.92,.10],[2.10,.07],[2.44,.13]].reduce((m,[x,d])=>Math.max(m,t>=x&&t<x+d?1:0),0);p.fu.gris.value=s;p.fu.gl.value=ro*.075;p.fu.gt.value=Math.floor(t*30)%50;
  return[e.render(),{vin:.64,glow:.16,ca:mix(.0009,.0030,s)+ro*.006}]}}
/* ───────── J · ¿y qué hago? ───────── */
{const e=S.J=nueva();const p1=pl('J1',40,40),p2=pl('J2',30,16,1850),p3=pl('J3',30,16,1850),p4=pl('J4',40,14);const mi=O.microPie(),hm=O.halo(900,1300,[1,.86,.6]);e.obj(hm,'detras',-420,2);e.obj(mi,'detras',-260,7);
 e.lin('a',{t:'yo mañana tengo que',px:96,x:930,y:186,...DE,...TX});e.lin('b',{t:'dar',px:96,x:930,y:296,...DE,...TX});e.lin('c',{...cond('UNA CHARLA',560),x:926,y:440,...DE,col:AMA,...TX});
 e.lin('d',{t:'estoy muy',px:104,x:960,y:236,...CE,...TX});e.lin('f',{...cond('NERVIOSO',860),x:960,y:492,...CE,col:AMA,...TX});e.lin('g',{t:'y… no sé',px:112,x:960,y:236,...CE,...TX});e.lin('h',{...cond('CÓMO EMPEZAR',860),x:960,y:430,...CE,...TX});e.lin('h2',{t:'¿y qué hago?',f:'ital',px:176,x:916,y:470,...DE,...TX});
 const cu=tarjeta(lienzo(24,220,g=>{g.fillStyle=CR;g.fillRect(4,4,16,212)}),20,190);e.obj(cu,'detras',-330,9);
 e.f=async k=>{const t=k/FPS,L=e.L,q=k<89?1:k<133?2:k<187?3:4;for(const n of['a','b','c'])L[n].g.visible=q===1;for(const n of['d','f'])L[n].g.visible=q===2;for(const n of['g','h'])L[n].g.visible=q===3;L.h2.g.visible=q===4;mi.visible=hm.visible=q===1;cu.visible=false;
  await e.va([p1,p2,p3,p4][q-1],q===1?k+9:q===2?k-89:q===3?k-122:k-187);const f=1-ss(t,6.96,7.52);
  mira(q===1?{z:t*24,x:-22+t*8,ry:-.006+t*.002}:q===2?{z:16+(t-2.97)*40,y:4}:q===3?{z:70+(t-4.43)*30,y:4}:{z:(t-6.23)*46,x:-14,y:-6},t);
  if(q===1){const u=ss(t,2.05,2.45);e.luz(.66,1,{x:.27,y:.58,r:.72,k:1,amb:.13});hm.u.op.value=.50*u;sit(hm,1610,760,-420,1);const v=exO(lin(t,1.95,2.45));sit(mi,1610,mix(1500,742,v),-260,.98);mi.u.op.value=1;mi.u.luz.value=mix(.35,1.1,u)}
  else if(q===2)e.luz(.62,1,{x:.24,y:.58,r:.60,k:1,amb:.09});else if(q===3)e.luz(.56,.97,{x:.24,y:.58,r:mix(.52,.44,ss(t,4.5,6)),k:1,amb:.06});else e.luz(.50*f,f,{x:.34,y:.60,r:.50,k:1,amb:.05});
  L.a.anima(sIn(t,1.28,96,{st:.013,d:.30}));L.b.anima(sIn(t,1.98,96,{d:.26}));L.c.anima(en(t,2.12,{st:.016}));L.d.anima(sIn(t,2.92,104,{st:.014,d:.26}));L.f.anima(junta(en(t,3.36,{st:.014,d:.18}),tiembla(t,1.1+.7*ss(t,3.6,4.3))));
  L.g.anima(sIn(t,4.40,112,{st:.02,d:.28}));const n=Math.floor(12*lin(t,4.98,5.62));L.h.anima(i=>({o:i<(n>4?n-1:n)?1:0}));
  if(q===3){const xs=L.h.L,j=Math.max(0,Math.min(L.h.n-1,(n>4?n-1:n)-1)),m=xs[j].userData,x=n===0?530:960+m.x+m.w*.5-L.h.px*.40+18;cu.visible=t<5.62||Math.floor((t-5.62)*3.4)%2===0;sit(cu,x,388,-330,1)}
  L.h2.anima(junta(sIn(t,6.24,176,{st:.014,d:.34}),i=>({o:f})));return[e.render(),{vin:mix(.62,.86,ss(t,4,6.4)),glow:.16*f,expo:f}]}}
/* ───────── Z · rótulo: el foco se enciende en su pared ───────── */
{const e=S.Z=nueva();const p=pl('Z',0,0,1920);const ti={modo:'tinta',z:-616,sombra:0,al:'cen',x:960};const A1=ajusta('MIGUEL ÁNGEL','cond',810),A2=ajusta('MARÍN','cond',810);
 e.lin('a',{t:'MIGUEL ÁNGEL',f:'cond',px:A1,y:236,...ti,col:TIN});e.lin('b',{t:'MARÍN',f:'cond',px:A2,y:660,...ti,col:'#c0101a'});e.lin('c',{t:'monologuista · 25 años subiéndose a un escenario',px:48,y:734,...ti,col:'#2a2620'});
 e.lin('d',{t:'¿Se quita el miedo a hablar en público?',px:76,y:872,...ti,col:TIN});e.lin('f',{t:'QUE NO SE ME NOTE  ·  EPISODIO 1  ·  CON DANI ESCARRÀ',f:'sans',px:27,y:946,...ti,col:'#8f0d14',tr:.15});
 e.f=async k=>{const t=(k-GOLPE)/FPS,L=e.L;await e.va(p,0);const on=t<0?0:1,f=1-ss(t,4.72,5.16),z=exO(lin(t,0,.42)),sh=t>0?Math.exp(-t*9):0;mira({z:-150*(1-z)+t*15,x:sh*10*Math.sin(t*90),y:sh*8*Math.sin(t*77)},t);
  e.luz(1.0*on*f*(1+.55*sh),1,{x:.5+.022*Math.sin(t*1.25),y:.525+.012*Math.sin(t*.9+1),r:mix(.60,.98,z)*(1+.012*Math.sin(t*1.7)),k:1,amb:.03,col:[1,.955,.86]},[1,.985,.95],.5);
  const g=a0=>i=>({o:t>=0?1:0,s:mix(1.16,1,z)});L.a.anima(g(0));L.b.anima(g(0));L.c.anima(pinta(t,.62,.008,.16));
  L.d.anima(pinta(t,1.18,.010,.16));L.f.anima(pinta(t,1.72,.006,.16));
  return[e.render(),{vin:.42,glow:.10,expo:on?f:0}]}}
/* ───────── línea de tiempo ───────── */
const TR=[{b:'B',a:'A',d:-6,n:12,modo:8},{b:'H',a:'B',d:-5,n:11,modo:11},{b:'D',a:'H',d:-9,n:18,modo:13},{b:'F',a:'D',d:-5,n:11,modo:1,sem:3,q:[.7,0,0,0]},{b:'E',a:'F',d:-5,n:11,modo:2,f:()=>S.F.hueco(),r:.020},{b:'I',a:'E',d:-6,n:12,modo:10},{b:'J',a:'I',d:-5,n:11,modo:6,q:[-1,0,0,0]}].map(x=>({...x,i:F0[x.b]+x.d}));
const quien=g=>{let r='A';for(const k in F0)if(g>=F0[k])r=k;return r},local=(s,g)=>g-F0[s];
window.DUR=DUR_F/FPS;window.F0=F0;
const mezO=(a,b,u)=>{const r={};for(const k of new Set([...Object.keys(a),...Object.keys(b)])){const d={vin:.8,glow:.16,niebla:0,flash:0,nc:[.46,.2,.24],expo:1,grano:.018,ca:.0009}[k];const x=a[k]??d,y=b[k]??d;r[k]=Array.isArray(x)?x.map((v,i)=>mix(v,y[i],u)):mix(x,y,u)}return r};
window.cuadro=async g=>{const tr=TR.find(x=>g>=x.i&&g<x.i+x.n);let A,B,o;
 if(tr){const p=(g-tr.i+.5)/tr.n;[A,o]=await S[tr.a].f(local(tr.a,g));let q=tr.q||[.5,.5,0,0];if(tr.modo===2){const h=tr.f();q=[h[0],h[1],tr.r,Math.log(2.2/tr.r)]}if(tr.modo===8)q=[0,.44,0,0];const[B1,o2]=await S[tr.b].f(local(tr.b,g));B=B1;o={...mezO(o,o2,sm(p)),modo:tr.modo,p,sem:tr.sem||1,q}}
 else{const s=quien(g);[A,o]=await S[s].f(local(s,g))}
 acaba(A,B,{grano:.018,...o,expo:(o.expo??1)*1.02,t:g/FPS});limpia()};
const out=document.createElement('canvas');const ox=out.getContext('2d');
window.captura=async(t,s=1,q=.95)=>{await window.cuadro(Math.round(t*FPS));out.width=W*s;out.height=H*s;ox.drawImage(ren.domElement,0,0,W*s,H*s);return out.toDataURL('image/jpeg',q).split(',')[1]};
window.listo=true;
