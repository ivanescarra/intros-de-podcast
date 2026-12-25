// Intro del podcast con Antonio Moar. Una escena por frase; t = segundos desde el inicio de la frase. Nadie se queda congelado: fuera de rango la imagen va y vuelve (pp).
import {T,W,H,FPS,C,cl,mix,lin,sm,ss,exO,cuO,cuI,io,atras,rnd,pulso,ren,cam,Plano,Linea,Escena,mira,acaba,limpia,ola,junta,apaga,cae,humo,tarjeta,lienzo,ajusta,proyecta,pase,cristal,nuevoRT,CREMA} from './motor.js';
import * as O from './cosas.js';
const {AMA,ROJ,CIA}=O;
const TI=await(await fetch('render/tiempos.json')).json(),F0={},LEN={};for(const x of TI){F0[x.id]=x.f0;LEN[x.id]=x.n}const FIN=TI.at(-1).f0+TI.at(-1).n;F0.Z=FIN;const DUR_F=FIN+92;
await Promise.all(["700 40px 'Bodoni 72'","italic 500 40px 'Bodoni 72'","40px 'HelveticaNeue-CondensedBlack'","800 40px Inter","300 40px 'Helvetica Neue'"].map(f=>document.fonts.load(f,'aé€'))).catch(()=>0);
const pp=(k,n)=>{const m=2*(n-1);k=((k%m)+m)%m;return k<n?k:m-k},mezV=(v,a,b,u)=>v.set(mix(a[0],b[0],u),mix(a[1],b[1],u),mix(a[2],b[2],u));
const N_={A:59,B:75,C1:52,C2:32,D:71,E:80,F1:6,F2:108,G:44,H1:26,H2:11,H3:47,I1:39,I2:36,J:91,K1:42,K2:43,L1:18,L2:76,M:81,N:35,O:66};
const S={};
const nueva=()=>{const e=new Escena();e.L={};e.lin=(k,o,capa='detras')=>{const l=new Linea(o);e[capa].add(l.g);l.g.traverse(m=>m.renderOrder=6);return e.L[k]=l};e.pon=p=>{e.pared.clear();e.pers.clear();e.pared.add(p.pared);e.pers.add(p.pers);e.P=p};e.luz=(p,f=p)=>{e.P.pu.luz.value=p;e.P.fu.luz.value=f};e.va=async(p,k)=>{e.pon(p);await p.carga(pp(k,N_[p.id]))};e.obj=(o,capa='detras',z,ro)=>{e[capa].add(o);if(z!==undefined)sit(o,960,540,z);if(ro!==undefined)o.renderOrder=ro;return o};return e};
const sit=(o,x,y,z,s=1)=>{const k=(C-z)/C;o.position.set((x-W/2)*k,(H/2-y)*k,z);o.scale.setScalar(k*s);return o};
const en=(t,a,{st=.022,y=80,d=.24}={})=>i=>{const u=lin(t,a+i*st,a+d+i*st);return{o:sm(u*2.4),y:(1-exO(u))*y,b:(1-u)*18,c:mix(.45,1,u)}};
const sIn=(t,a,px,o={})=>ola(t,a,{d:.40,st:.018,...o})(px);
const X=(t,f,a,d=.15)=>junta(f,apaga(t,a,d));   // entra con f y se apaga en a
const CX={A:1520,F:1486,G:1366,H:1380,N:1392,O:1431,B:1413,C:1435,D:1411,I:1408,J:1394,K:1372,L1:1540,L2:1429,M:1394},cF=1410,cC=1450; // centro de la cara en el plano medio y en el primer plano (px de 2560)
const Mi={cx:cF,cy:400,px:.255,py:.42,w:1880},Md={cx:cF,cy:400,px:.752,py:.42,w:1880},Cd={cx:cC,cy:440,px:.722,py:.435,w:1960},Ci={cx:cC,cy:440,px:.235,py:.435,w:2040},GEN={cx:1280,cy:700,px:.5,py:.5,w:2360};
const cond=(t,w)=>({t,f:'cond',px:ajusta(t,'cond',w)});
/* ───────── A · 3.600 conferencias ───────── */
{const e=S.A=nueva();const p=new Plano('A',{...Cd,cx:CX.A});const pu=O.puntos(2560,1440);e.obj(pu,'detras',-560,0);pu.scale.setScalar(1);
 e.lin('a',{t:'creo que he dado unas',px:92,x:112,y:186,z:-240,ry:.08});e.lin('n',{t:'3.600',chars:'0123456789.',f:'sans',px:326,x:104,y:470,z:-300,ry:.08,col:AMA,kl:0});e.lin('c',{t:'conferencias',px:158,x:226,y:644,z:-240,ry:.08});
 e.f=async k=>{const t=k/FPS+11/24,L=e.L;await e.va(p,k);mira({z:t*50,x:34-t*18,y:4,ry:.008-t*.004},t);
  L.a.anima(sIn(t,.40,92,{st:.013,d:.34}));const v=Math.round(3600*io(lin(t,.92,1.92)));L.n.pon(v>=1000?`${v/1000|0}.${String(v%1000).padStart(3,'0')}`:String(v));L.n.g.scale.setScalar(L.n.k*(1+.05*pulso(t,1.92,.04,.2)));L.n.anima(i=>({o:ss(t,.90,1.04),b:12*(1-ss(t,.90,1.16)),c:1+.45*pulso(t,1.92,.03,.18)}));L.c.anima(sIn(t,2.12,158,{st:.02,d:.36}));
  pu.u.n.value=.02+.98*io(lin(t,.92,1.98))*(t>.9?1:0);pu.visible=t>.9;pu.u.t.value=t;pu.u.o.value.set(.10,.60);
  const on=ss(t,.36,.62),g=ss(t,.9,1.9);e.luz(on*mix(.88,.52,g)*(1+.35*pulso(t,1.94,.03,.14)),mix(.5,1,on));p.fu.desp.value=Math.max(.45,0);return[e.render(),{vin:.56,glow:.18}]}}
/* ───────── B · cuatro hijos ───────── */
{const e=S.B=nueva();const p=new Plano('B',{...Mi,cx:CX.B});const hi=O.hijos();e.obj(hi,'detras',-300,3);hi.rotation.y=-.06;
 e.lin('a',{t:'tengo',px:124,x:842,y:178,z:-240,ry:-.06});e.lin('b',{...cond('CUATRO HIJOS',900),x:838,y:392,z:-300,ry:-.06});e.lin('c',{...cond('TRES TRABAJAN',960),x:838,y:330,z:-300,ry:-.06});e.lin('d',{t:'y uno es',px:124,x:842,y:178,z:-240,ry:-.06});e.lin('f',{t:'conferenciante',px:152,x:842,y:340,z:-240,ry:-.06,col:AMA,kl:0});
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);mira({z:t*48,x:-30+t*16,ry:-.008+t*.004},t);
  L.a.anima(X(t,sIn(t,.02,124,{d:.32}),.90,.10));L.b.anima(X(t,en(t,.22,{st:.016}),.92,.10));L.c.anima(X(t,en(t,.98,{st:.014}),1.70,.12));L.d.anima(sIn(t,1.74,124,{d:.30}));L.f.anima(sIn(t,2.02,152,{d:.32,st:.014}));
  hi.dib([0,1,2,3].map(i=>lin(t,.26+i*.09,.56+i*.09)),[1.08,1.24,1.40].map(a=>lin(t,a,a+.24)),lin(t,1.92,2.24),t);sit(hi,1412,742,-300,.98);hi.u.luz.value=1.08;
  const q=ss(t,1.9,2.25);e.luz(mix(.86,.50,q),1);p.fu.desp.value=Math.max(.45,0);return[e.render(),{vin:mix(.52,.74,q),glow:.20}]};
 e.foco=()=>{const v=new T.Vector3(.365*930,-.12*508,0).applyMatrix4(hi.matrixWorld);v.project(cam);return[v.x*.5+.5,v.y*.5+.5]}}
/* ───────── C · sin manipular ───────── */
{const e=S.C=nueva();const p1=new Plano('C1',{...Md,cx:CX.C,py:.505}),p2=new Plano('C2',{...Md,cx:CX.C,w:1640,py:.51});const ma=O.mando();e.obj(ma,'detras',-300,5);
 e.lin('a',{t:'intentar',px:128,x:104,y:150,z:-240,ry:.08});e.lin('b',{...cond('CAMBIAR',700),x:98,y:400,z:-320,ry:.08});e.lin('s',{t:'sin',px:150,x:104,y:372,z:-240,ry:.08});e.lin('m',{...cond('MANIPULAR',800),tr:.02,x:362,y:378,z:-300,ry:.08,col:ROJ,kl:0});
 e.lin('c',{t:'el comportamiento',px:112,x:104,y:150,z:-240,ry:.08});e.lin('d',{...cond('DE LOS DEMÁS',980),x:98,y:376,z:-320,ry:.08});
 const hm=new T.MeshBasicMaterial({color:0xe9e0d0,transparent:true,depthTest:false,depthWrite:false}),Hi=[...Array(9)].map(()=>{const q=new T.Mesh(new T.PlaneGeometry(1,1),hm);q.frustumCulled=false;q.renderOrder=5;e.L.m.g.add(q);return q});
 e.f=async k=>{const t=k/FPS,L=e.L,a=k<52,p=a?p1:p2;await e.va(p,a?k:k-52);mira(a?{z:t*50,x:32-t*18,ry:.008-t*.004}:{z:(t-2.167)*52,x:24-(t-2.167)*18,ry:.006},t);
  L.a.anima(X(t,sIn(t,.0,128,{d:.32}),1.02,.10));L.b.anima(X(t,en(t,.40,{st:.02}),1.04,.10));L.s.anima(X(t,sIn(t,1.08,150,{d:.28}),2.06,.10));
  // cada letra cuelga de un hilo; en «manipular» se cortan
  const TC=1.98,R=400,baja=i=>exO(lin(t,1.10+i*.020,1.44+i*.020)),an=i=>.042*Math.sin((t-1)*6.4+i*.40)*Math.exp(-Math.max(0,t-1.1)*.9)+.014*Math.sin(t*5+i),cap=L.m.px*1.02;
  L.m.anima((i,n,q)=>{const b=baja(i),g=an(i),o=ss(t,1.08+i*.020,1.18+i*.020);if(o<=0)return{o:0};if(t<TC+i*.012)return{o,x:(R)*Math.sin(g),y:-(1-b)*620,rz:g,b:(1-b)*10};const u=t-TC-i*.012;return{o:o*(1-ss(u,.30,.46)),x:R*Math.sin(an(i))+(rnd(i*7)-.5)*200*u,y:1900*u*u-60*u,rz:g+(rnd(i*5)-.5)*5*u,b:18*u}});
  Hi.forEach((h,i)=>{const q=L.m.L[i].userData,b=baja(i),g=t<TC?an(i):an(i)*2.2*Math.cos((t-TC)*20),su=Math.pow(lin(t,TC,TC+.22),1.4);const top=cap*.5+R,largo=Math.max(1,(R-cap*.46)*(1-su*.97)),y0=top+(1-b)*620;h.visible=t>1.08&&su<1;h.scale.set(4.2,largo,1);h.position.set(q.x+Math.sin(g)*largo/2,y0-Math.cos(g)*largo/2,-4);h.rotation.z=g});
  {const b=exO(lin(t,1.04,1.40)),j=Math.pow(lin(t,TC+.02,TC+.30),2);ma.visible=t>1.04&&j<1;sit(ma,770,mix(-160,46,b)-j*300+4*Math.sin(t*6),-296,.90);ma.rotation.z=.016*Math.sin(t*5)*(t<TC?1:3);ma.rotation.y=.08}
  L.c.anima(X(t,sIn(t,2.26,112,{st:.012,d:.30}),9));L.d.anima(en(t,2.80,{st:.018}));
  const q=a?ss(t,1.04,1.4)*(1-ss(t,TC,TC+.2)):0;e.luz(mix(.86,.56,q)*(1+.35*pulso(t,TC+.02,.03,.14)),1);mezV(p.pu.tinte.value,[1,1,1],[1.6,.58,.76],q);p.fu.desp.value=Math.max(.45,q);return[e.render(),{vin:mix(.52,.80,q),glow:.16}]}}
/* ───────── D · de lo que HACEMOS a lo que SOMOS ───────── */
{const e=S.D=nueva();const p=new Plano('D',{...Mi,cx:CX.D});const px=ajusta('HACEMOS','cond',820);const pa=O.pastilla();e.obj(pa,'detras',-240,6);
 e.lin('a',{t:'no va a cambiar',px:116,x:980,y:300,z:-240,ry:-.06});e.lin('b',{t:'lo que',px:116,x:980,y:424,z:-240,ry:-.06});e.lin('h',{t:'HACEMOS',f:'cond',px,x:976,y:700,z:-300,ry:-.06});e.lin('s',{t:'SOMOS',f:'cond',px,x:976,y:700,z:-300,ry:-.06,col:AMA,kl:0});e.lin('c',{t:'va a cambiar',px:116,x:980,y:300,z:-240,ry:-.06});
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);const z=io(lin(t,2.78,3.42));mira({z:t*40+z*760,x:-28+t*14+z*470,y:-z*70,ry:-.008+t*.004},t);
  pa.u.op.value=ss(t,.02,.16);sit(pa,1140,146,-240,.86*atras(lin(t,.0,.30),1.8));pa.rotation.y=-.06;
  L.a.anima(X(t,sIn(t,.04,116,{st:.014,d:.34}),1.98,.12));L.b.anima(sIn(t,.50,116,{d:.32}));L.c.anima(sIn(t,2.06,116,{st:.012,d:.30}));
  // H-A-C-E caen; M-O-S se quedan y pasan a ser SOMOS
  const TM=2.30,xs=L.s.L,u=io(lin(t,TM+.04,TM+.30));const hx=L.h.L.map(m=>m.userData);
  L.h.anima(junta(en(t,.84,{st:.022}),(i,n,q)=>{if(i<4){const f=Math.max(0,t-TM-i*.02);return f?{y:1700*f*f-90*f,rz:(rnd(i*5)-.5)*5*f,x:(rnd(i*7)-.5)*260*f,b:16*f,o:1-ss(f,.24,.40)}:{}}return{x:(xs[i-2].userData.x-q.x)*u,o:u>=1?0:1,c:1+.3*u}}));
  L.s.anima((i,n,q)=>i<2?(()=>{const v=lin(t,TM+.10+i*.05,TM+.32+i*.05);return{o:sm(v*2.4),y:-(1-exO(v))*260,b:(1-v)*16,c:1.05}})():{o:u>=1?1:0,c:1.05+.5*pulso(t,TM+.34,.03,.16)});
  const g=ss(t,2.0,2.6);e.luz(mix(.86,.60,g),1);mezV(p.pu.tinte.value,[1,1,1],[.55,1.05,1.20],g);p.fu.desp.value=Math.max(.45,g*.25);return[e.render(),{vin:mix(.52,.76,g),glow:mix(.16,.22,g)}]}}
/* ───────── E · la IA nunca ha tenido un hijo ───────── */
{const e=S.E=nueva();const p=new Plano('E',GEN);const ch=O.chat();e.obj(ch,'detras',-500,3);
 e.lin('a',{t:'pero nunca',px:112,x:945,y:122,z:-490,al:'cen',kl:0});e.lin('a2',{t:'ha tenido',px:112,x:945,y:236,z:-490,al:'cen',kl:0});e.lin('n',{...cond('NINGUNO',592),x:945,y:480,z:-520,al:'cen',col:ROJ,kl:0});
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);mira({z:20+t*36,x:-8+t*6,y:8-t*2},t);const f=lin(t,1.90,2.20),b=exO(lin(t,-.10,.26));
  ch.visible=f<1;ch.dib(lin(t,.10,.92),lin(t,.92,1.78),t);sit(ch,945,mix(-420,326,b)+f*f*640,-500-f*160,.93);ch.rotation.x=-.9*f*f;ch.rotation.z=.16*f*f;ch.u.op.value=1-ss(f,.55,1);ch.u.luz.value=mix(1.05,.6,f);
  L.a.anima(sIn(t,1.94,112,{d:.30}));L.a2.anima(sIn(t,2.24,112,{d:.32}));L.n.anima(junta(en(t,2.58,{st:.018,d:.2}),i=>({c:1.08+.4*pulso(t,2.78,.03,.14)})));
  const q=ss(t,1.9,2.6);e.luz(mix(.80,.62,q),mix(1,.96,q));mezV(p.pu.tinte.value,[.86,1.0,1.12],[1.25,.72,.86],q);p.fu.desp.value=Math.max(.45,q);return[e.render(),{vin:mix(.54,.74,q),glow:.18}]};
 e.hueco=()=>proyecta(e.L.n.L[6])}
/* ───────── F · muere a los 30, lo entierran a los 75 ───────── */
{const e=S.F=nueva();const p1=new Plano('F1',{...Cd,cx:CX.F,w:2140}),p2=new Plano('F2',{...Cd,cx:CX.F});const la=O.latido();e.obj(la,'detras',-320,3);la.rotation.y=.06;
 e.lin('a',{t:'hay gente que',px:122,x:112,y:176,z:-240,ry:.08});e.lin('b',{...cond('MUERE',640),x:106,y:478,z:-300,ry:.08});e.lin('c',{t:'a los',px:140,x:112,y:210,z:-240,ry:.08});e.lin('d',{t:'30',f:'sans',px:420,x:440,y:470,z:-300,ry:.08,col:AMA,kl:0});
 e.lin('g',{t:'y la entierran',px:122,x:112,y:176,z:-240,ry:.08});e.lin('h',{...cond('A LOS 75',800),x:106,y:466,z:-300,ry:.08});e.lin('i',{t:'pero ya',px:132,x:112,y:190,z:-240,ry:.08});e.lin('j',{...cond('SE HA MUERTO',890),x:106,y:440,z:-300,ry:.08,col:ROJ,kl:0});
 e.f=async k=>{const t=k/FPS,L=e.L,a=k<10,p=a?p1:p2;await e.va(p,a?k-4:k-10);mira({z:a?t*40:(t-.41)*22,x:32-t*7,ry:.008-t*.0016},t);
  L.a.anima(X(t,sIn(t,.10,122,{st:.014,d:.32}),1.38,.12));L.b.anima(X(t,en(t,.62,{st:.026}),1.42,.12));L.c.anima(X(t,sIn(t,1.46,140,{d:.28}),2.16,.10));L.d.anima(X(t,junta(en(t,1.58,{st:.05,y:110}),i=>({c:1.05+.5*pulso(t,1.78,.03,.16)})),2.18,.10));
  L.g.anima(X(t,sIn(t,2.22,122,{st:.013,d:.32}),3.74,.12));L.h.anima(X(t,en(t,2.92,{st:.022}),3.76,.12));L.i.anima(sIn(t,3.86,132,{d:.32}));L.j.anima(junta(en(t,4.26,{st:.022}),i=>({c:1.06})));
  const x=t<1.68?mix(6,la.A,lin(t,.06,1.68)):mix(la.A,la.B,lin(t,1.78,3.12));la.dib(x,lin(t,1.68,1.90),lin(t,3.08,3.40));sit(la,612,712,-320,.84);la.rotation.y=.06;la.u.luz.value=1.08;
  const m=ss(t,1.66,2.2),z=ss(t,3.9,4.7);p.pu.sat.value=mix(.86,.10,m);e.luz(mix(mix(.86,.66,m),.44,z)*(1+.3*pulso(t,1.70,.03,.14)),mix(1,.92,z));mezV(p.fu.tinte.value,[1,1,1],[.95,.96,1.0],m);p.fu.desp.value=Math.max(.45,m);return[e.render(),{vin:mix(.52,.86,Math.max(m*.7,z)),glow:.17}]};
 e.linea=()=>.5-(760-540)/1080*.92}
/* ───────── G · los años que te quedan ───────── */
{const e=S.G=nueva();const p=new Plano('G',{...Ci,cx:CX.G,px:.262});const re=O.reloj();e.obj(re,'detras',-280,4);
 e.lin('a',{t:'los años',px:136,x:884,y:200,z:-240,ry:-.08});e.lin('b',{...cond('QUE TIENES',600),x:880,y:418,z:-300,ry:-.08});e.lin('c',{t:'son los que te',px:112,x:884,y:200,z:-240,ry:-.08});e.lin('d',{...cond('QUEDAN',600),x:880,y:494,z:-300,ry:-.08,col:AMA,kl:0});
 e.f=async k=>{const t=k/FPS+4/24,L=e.L;await e.va(p,k);mira({z:t*62,x:-30+t*20,ry:-.008+t*.005},t);
  L.a.anima(X(t,sIn(t,.26,136,{d:.32}),.98,.10));L.b.anima(X(t,en(t,.62,{st:.018}),1.0,.10));L.c.anima(sIn(t,1.04,112,{st:.012,d:.30}));L.d.anima(junta(en(t,1.40,{st:.02}),i=>({c:1.05+.4*pulso(t,1.62,.03,.16)})));
  const g=io(lin(t,.98,1.36)),s=t<.98?mix(.34,.86,lin(t,0,.98)):g<1?.86:mix(.14,.22,lin(t,1.36,2.2));re.dib(s,g<=0||g>=1);sit(re,1690,mix(-420,500,exO(lin(t,-.05,.34))),-280,.98+.05*Math.sin(g*3.14));re.rotation.z=g<1?-Math.PI*g:0;re.rotation.y=-.10;re.u.luz.value=1.12;
  const q=ss(t,1.3,1.7);e.luz(mix(.80,.68,q),1);mezV(p.pu.tinte.value,[1,1,1],[1.18,.95,.90],q);p.fu.desp.value=Math.max(.45,0);return[e.render(),{vin:.60,glow:.20}]}}
/* ───────── H · 18 gastados, 82 por delante ───────── */
{const e=S.H=nueva();const p1=new Plano('H1',GEN),p2=new Plano('H2',{...Cd,cx:CX.H,px:.685,w:1960}),p3=new Plano('H3',{...Cd,cx:CX.H,px:.70,w:1900});const a1=O.anos();e.obj(a1,'detras',-500,3);
 e.lin('n',{t:'18',chars:'0123456789',f:'sans',px:290,x:945,y:268,z:-490,al:'cen',kl:0});e.lin('g',{t:'gastados',px:112,x:945,y:386,z:-490,al:'cen',kl:0,col:ROJ});
 e.lin('a',{t:'y tienes',px:124,x:112,y:166,z:-240,ry:.08});e.lin('m',{t:'82',chars:'0123456789',f:'sans',px:350,x:100,y:456,z:-300,ry:.08,col:AMA,kl:0});e.lin('d',{t:'por delante',px:150,x:276,y:636,z:-240,ry:.08});
 e.f=async k=>{const t=k/FPS,L=e.L,a=k<26,p=a?p1:k<37?p2:p3;await e.va(p,a?k:k<37?k-26:k-37);if(a)mira({z:24+t*60,x:-6+t*8,y:8},t);else mira({z:(t-1.083)*26,x:30-(t-1.083)*12,ry:.007-(t-1.083)*.002},t);
  const q=lin(t,.10,.66),l=io(lin(t,1.42,2.22));a1.dib(1,a?q:1,l,t);if(a){sit(a1,945,514,-500,.44);a1.rotation.y=0}else{sit(a1,560,806,-300,.62);a1.rotation.y=.06}a1.u.luz.value=1.06;
  L.n.pon(String(Math.max(1,Math.round(18*q))));L.n.anima(i=>({o:a?ss(t,-.02,.10):0,c:1+.4*pulso(t,.66,.03,.14)}));L.g.anima(a?sIn(t,.34,112,{d:.28}):()=>({o:0}));
  L.a.anima(a?()=>({o:0}):sIn(t,1.06,124,{d:.32}));const v=Math.max(1,Math.round(82*l));L.m.pon(String(v));L.m.g.scale.setScalar(L.m.k*(1+.05*pulso(t,2.22,.04,.2)));L.m.anima(i=>({o:a?0:ss(t,1.42,1.54),b:12*(1-ss(t,1.42,1.62)),c:1+.4*pulso(t,2.22,.03,.18)}));L.d.anima(a?()=>({o:0}):sIn(t,2.36,166,{d:.40,st:.03}));
  e.luz(a?.66:mix(.62,.84,ss(t,1.4,2.3)),1);p.fu.desp.value=Math.max(.45,0);return[e.render(),{vin:.60,glow:.20}]}}
/* ───────── I · un tío con fracaso vale oro ───────── */
{const e=S.I=nueva();const p1=new Plano('I1',{...Mi,cx:CX.I}),p2=new Plano('I2',{...Mi,cx:CX.I,w:1620,px:.25});const cu=O.curri(),or=O.oro('VALE ORO'),mo=O.motas(2500,1400);e.obj(cu,'detras',-260,4);e.obj(or,'detras',-280,6);e.obj(mo,'detras',-420,2);mo.scale.setScalar(1);
 e.lin('a',{t:'no te contratan',px:96,x:800,y:178,z:-240,ry:-.06});e.lin('b',{t:'si no has',px:96,x:800,y:300,z:-240,ry:-.06});e.lin('c',{...cond('FRACASADO',600),x:796,y:480,z:-280,ry:-.06,col:ROJ,kl:0});e.lin('d',{t:'un tío con fracaso',px:118,x:800,y:220,z:-240,ry:-.06});
 e.f=async k=>{const t=k/FPS,L=e.L,a=k<39,p=a?p1:p2;await e.va(p,a?k:k-39);mira(a?{z:t*54,x:-30+t*18,ry:-.008+t*.004}:{z:(t-1.625)*50,x:-26+(t-1.625)*16,ry:-.006},t);
  L.a.anima(X(t,sIn(t,.24,96,{st:.013,d:.32}),1.60,.03));L.b.anima(X(t,sIn(t,.90,96,{d:.26}),1.60,.03));L.c.anima(X(t,en(t,1.04,{st:.014}),1.60,.03));
  const u=exO(lin(t,-.04,.34));cu.visible=a;if(a)cu.dib(lin(t,1.08,1.28),lin(t,.56,.76));sit(cu,1650,mix(1600,560,u),-260,1.04+.02*pulso(t,.70,.03,.1));cu.rotation.z=.05+.10*(1-u);cu.rotation.y=-.10;
  L.d.anima(a?()=>({o:0}):sIn(t,1.64,118,{st:.012,d:.34}));or.visible=t>2.40;if(or.visible){const v=lin(t,2.42,2.66);or.dib(lin(t,2.62,3.25),1);sit(or,1306,mix(560,452,exO(v)),-280,(.90+.10*exO(v))*1.04);or.u.op.value=sm(v*2.4);or.u.blur.value=(1-v)*16;or.rotation.y=-.06}
  mo.visible=t>2.30;mo.u.t.value=t;mo.u.op.value=ss(t,2.36,2.7);
  const q=a?0:ss(t,1.7,2.6);e.luz(mix(.84,.70,q)*(1+.4*pulso(t,2.62,.03,.16)),1);p.pu.sat.value=mix(.86,.06,q);mezV(p.pu.tinte.value,[1,1,1],[1.75,1.22,.42],q);mezV(p.fu.tinte.value,[1,1,1],[1.06,1.0,.90],q);p.fu.desp.value=Math.max(.45,q);return[e.render(),{vin:mix(.52,.72,q),glow:mix(.16,.26,q)}]}}
/* ───────── J · un guardaespaldas al que ya le hayan disparado ───────── */
{const e=S.J=nueva();const p=new Plano('J',{cx:CX.J,cy:400,px:.42,py:.445,w:2180});const ag=O.agujeros([[300,196,44],[1574,226,50],[1284,150,36]]);{const ga=new T.Group();ga.add(ag);ga.renderOrder=9;ag.renderOrder=9;sit(ag,960,540,-300);e.detras.add(ga)}
 e.lin('a',{t:'contratar una',px:116,x:96,y:190,z:-240,kl:0});e.lin('b',{t:'persona de seguridad',px:104,x:1828,y:190,z:-240,al:'der',kl:0});e.lin('g',{...cond('GUARDAESPALDAS',1740),x:960,y:318,z:-300,al:'cen',kl:0});e.lin('c',{t:'que ya le hayan',px:104,x:1236,y:560,z:-240,kl:0});e.lin('d',{...cond('DISPARADO',620),x:1232,y:772,z:-260,col:ROJ,kl:0});
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);const I=[3.10,3.28,3.46],sh=I.reduce((s,a)=>s+(t>a?Math.exp(-(t-a)*11):0),0);mira({z:t*28,x:-10+t*6+sh*13*Math.sin(t*90),y:8-t*3+sh*10*Math.sin(t*77)},t);
  L.a.anima(X(t,sIn(t,.02,116,{d:.32}),1.44,.14));L.b.anima(X(t,sIn(t,.72,104,{st:.013,d:.32}),1.46,.14));L.g.anima(junta(en(t,1.52,{st:.020,y:100}),i=>({c:1+.35*sh*(rnd(i*3)>.5?1:0)})));L.c.anima(sIn(t,2.18,104,{st:.013,d:.32}));L.d.anima(junta(en(t,3.04,{st:.018,d:.2}),i=>({c:1.06})));
  ag.dib(I.map(a=>lin(t,a,a+.10)));const q=ss(t,3.0,3.3);e.luz(mix(.82,.62,q)*(1+.5*Math.min(1,sh)),1);mezV(p.pu.tinte.value,[1,1,1],[1.6,.58,.76],q);p.fu.desp.value=Math.max(.45,q);return[e.render(),{vin:mix(.52,.76,q),glow:.17,flash:.10*Math.min(1,sh)}]}}
/* ───────── K · ningún avión se estrella por turbulencias ───────── */
{const e=S.K=nueva();const p1=new Plano('K1',{...Mi,cx:CX.K}),p2=new Plano('K2',{...GEN,py:.565});const av=O.avion(),nb=O.nubes(2700,1500),nf=O.nubes(2500,1400);e.obj(nb,'detras',-560,1);nb.scale.setScalar(1);e.obj(av,'detras',-420,4);e.obj(nf,'detras',-380,5);nf.scale.setScalar(1);
 e.lin('a',{t:'siempre digo que',px:118,x:842,y:190,z:-240,ry:-.06,kl:0});e.lin('b',{t:'ningún',px:150,x:842,y:168,z:-240,ry:-.06,kl:0});e.lin('c',{...cond('AVIÓN',620),x:838,y:538,z:-300,ry:-.06,col:AMA,kl:0});e.lin('d',{t:'se ha estrellado por',px:92,x:938,y:112,z:-480,al:'cen',kl:0});e.lin('f',{...cond('TURBULENCIAS',830),x:930,y:290,z:-500,al:'cen',kl:0});
 e.f=async k=>{const t=k/FPS+8/24,L=e.L,a=k<42,p=a?p1:p2;await e.va(p,a?k:k-42);const s=a?0:ss(t,2.5,2.9),v=s*(.6+.4*Math.sin(t*7));mira(a?{z:t*48,x:-30+t*16,ry:-.008+t*.004}:{z:26+(t-2.08)*30,x:-4+v*13*Math.sin(t*41),y:8+v*11*Math.sin(t*53),rz:v*.007*Math.sin(t*33)},t);
  L.a.anima(X(t,sIn(t,.36,118,{st:.012,d:.30}),1.12,.10));L.b.anima(X(t,sIn(t,1.16,150,{d:.28}),2.05,.03));L.c.anima(X(t,en(t,1.40,{st:.03}),2.05,.03));L.d.anima(a?()=>({o:0}):sIn(t,1.98,92,{st:.012,d:.28}));
  L.f.anima(a?()=>({o:0}):junta(en(t,2.72,{st:.016}),i=>({y:11*Math.sin(t*13+i*.9)*s,x:5*Math.sin(t*17+i*1.7)*s,rz:.05*Math.sin(t*11+i*1.3)*s})));
  if(a){const u=lin(t,.10,2.2);sit(av,mix(-120,2150,u*(.75+.25*u)),mix(770,690,u),-420,.92);av.rotation.z=.05}else{const y=26*Math.sin(t*9)+15*Math.sin(t*23),r=.055*Math.sin(t*8+1)+.02*Math.sin(t*21);sit(av,mix(820,1010,lin(t,2.08,3.9)),540+y,-420,.56);av.rotation.z=r}
  nb.u.d.value=t*.42;nb.u.y0.value=a?.16:.40;nb.u.a.value=a?.85*ss(t,.0,.5):.92;nb.u.luz.value=a?.78:.70;nf.u.d.value=t*.85+4;nf.u.y0.value=a?.10:.33;nf.u.a.value=a?.60*ss(t,.1,.7):.66;nf.u.luz.value=.92;
  e.luz(a?.84:mix(.80,.66,s),1);if(!a)mezV(p.pu.tinte.value,[.80,.92,1.25],[.80,.86,1.2],s);p.fu.desp.value=Math.max(.45,0);return[e.render(),{vin:.54,glow:.14,flash:a?0:.15*pulso(t,2.98,.02,.07)+.10*pulso(t,3.40,.02,.06)}]}}
/* ───────── L · la arquitectura de tu vida ───────── */
{const e=S.L=nueva();const G={cx:CX.L2,cy:400,px:.785,py:.42,w:1980},p2=new Plano('L2',{...G,w:1800});const rj=O.reja(2560,1440),ob=O.obra();e.obj(rj,'detras',-560,0);rj.scale.setScalar(1);e.obj(ob,'detras',-330,3);
 e.lin('a',{t:'hay un',px:128,x:664,y:180,z:-240,ry:.06});e.lin('n',{t:'5 %',f:'sans',px:300,x:650,y:440,z:-280,ry:.06,col:AMA,kl:0});e.lin('b',{t:'de decisiones',px:94,x:776,y:556,z:-240,ry:.06});e.lin('c',{t:'que marcan',px:112,x:664,y:180,z:-240,ry:.06});e.lin('d',{...cond('LA ARQUITECTURA',600),x:660,y:336,z:-280,ry:.06});e.lin('f',{t:'de tu vida',px:134,x:736,y:490,z:-240,ry:.06,col:AMA,kl:0});
 e.f=async k=>{const t=k/FPS+.75,L=e.L,p=p2;await e.va(p,k);mira({z:(t-.75)*26,x:24-(t-.75)*8,ry:.006-(t-.75)*.001},t);
  L.a.anima(X(t,sIn(t,.76,128,{d:.28}),2.22,.12));L.n.anima(X(t,junta(en(t,.96,{st:.05,y:110}),i=>({c:1.05+.5*pulso(t,1.10,.03,.16)})),2.24,.12));L.b.anima(X(t,sIn(t,1.50,96,{st:.013,d:.32}),2.26,.12));L.c.anima(sIn(t,2.32,112,{st:.014,d:.32}));L.d.anima(en(t,2.90,{st:.014}));L.f.anima(sIn(t,3.42,138,{st:.018,d:.34}));
  rj.u.u.value=lin(t,.62,1.5)*1.3;ob.dib(lin(t,.70,2.9),ss(t,1.90,2.2));sit(ob,322,556,-330,.98);ob.rotation.y=.06;ob.u.luz.value=1.1;
  e.luz(mix(.80,.60,ss(t,.7,1.4)),1);mezV(p.pu.tinte.value,[1,1,1],[.62,.95,1.15],ss(t,.66,1.2));p.fu.desp.value=Math.max(.45,0);return[e.render(),{vin:.62,glow:.20}]}}
/* ───────── M · el músculo se construye cuando descansas ───────── */
{const e=S.M=nueva();const p=new Plano('M',{...Mi,cx:CX.M,w:1820});const lu=O.luna(),es=O.estrellas(2560,1440),ba=O.barra();e.obj(es,'detras',-560,0);es.scale.setScalar(1);e.obj(lu,'detras',-420,1);e.obj(ba,'detras',-230,7);
 e.lin('a',{t:'el músculo',px:134,x:842,y:190,z:-240,ry:-.06});e.lin('b',{...cond('SE CONSTRUYE',930),x:838,y:428,z:-300,ry:-.06});e.lin('c',{t:'cuando',px:124,x:842,y:310,z:-240,ry:-.06,kl:0});e.lin('d',{t:'descansas',px:236,x:836,y:520,z:-260,ry:-.06,kl:0});e.lin('g',{t:'no cuando lo',px:124,x:842,y:190,z:-240,ry:-.06});e.lin('h',{...cond('ROMPES',760),x:838,y:510,z:-300,ry:-.06,col:ROJ,kl:0});e.lin('i',{t:'en el gimnasio',px:112,x:900,y:640,z:-240,ry:-.06});
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);const G=2.92,sh=t>G?Math.exp(-(t-G)*7):0;mira({z:t*36,x:-30+t*11+sh*14*Math.sin(t*88),y:sh*24*Math.sin(t*71),ry:-.007+t*.002},t);
  L.a.anima(X(t,sIn(t,.02,134,{d:.32}),.80,.10));L.b.anima(X(t,en(t,.34,{st:.014}),.82,.10));L.c.anima(X(t,sIn(t,.80,124,{d:.30}),1.80,.12));L.d.anima(X(t,junta(sIn(t,.90,236,{d:.38,st:.018}),i=>({y:-5*Math.sin(t*3.4+i*.5)})),1.82,.12));
  L.g.anima(sIn(t,1.84,124,{st:.010,d:.28}));const ro=exO(lin(t,2.44,2.70));L.h.anima(junta(en(t,2.16,{st:.02}),i=>({c:1.06,rz:(rnd(i*5+2)-.5)*.26*ro,y:(rnd(i*9+1)-.5)*54*ro,x:(i-2.5)*9*ro})));L.i.anima(sIn(t,2.60,112,{st:.013,d:.30}));
  const n=ss(t,.76,1.04)*(1-ss(t,1.80,2.02));lu.visible=es.visible=n>.004;lu.u.op.value=n;es.u.op.value=n*.95;es.u.t.value=t;sit(lu,1640,mix(420,216,ss(t,.76,1.8)),-420,.62);
  {const u=lin(t,2.60,G),r=t>G?Math.abs(Math.sin((t-G)*15))*46*Math.exp(-(t-G)*8):0;ba.visible=t>2.60;sit(ba,1380,mix(-380,888,u*u)-r,-230,.66);ba.rotation.z=.05*(1-u)+(t>G?.02*Math.sin((t-G)*26)*Math.exp(-(t-G)*7):0);ba.rotation.y=-.05}
  const q=ss(t,2.1,2.5);e.luz(mix(mix(.84,.34,n),.60,q)*(1+.3*sh),mix(1,.80,n));if(n>0)mezV(p.pu.tinte.value,[1,1,1],[.62,.80,1.12],n);else mezV(p.pu.tinte.value,[1,1,1],[1.6,.58,.74],q);mezV(p.fu.tinte.value,[1,1,1],[.88,.94,1.08],n);p.fu.desp.value=Math.max(.45,q);return[e.render(),{vin:mix(.52,.74,Math.max(n,q)),glow:mix(.16,.24,n)}]}}
/* ───────── N · me gustaría / quiero ───────── */
{const e=S.N=nueva();const p=new Plano('N',{...Cd,cx:CX.N,px:.698,w:1940});e.lin('a',{t:'no es lo mismo',px:112,x:108,y:122,z:-240,ry:.08});e.lin('b',{t:'me gustaría',f:'ital',px:168,x:104,y:276,z:-240,ry:.08,col:'#cfc6e6'});e.lin('q',{t:'que',px:110,x:850,y:276,z:-240,ry:.08});e.lin('c',{...cond('QUIERO',880),x:98,y:640,z:-300,ry:.08,col:AMA,kl:0});
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);const g=t>.98?Math.exp(-(t-.98)*7):0;mira({z:t*44+30*g,x:32-t*16+g*8*Math.sin(t*80),ry:.007-t*.003},t);
  L.a.anima(sIn(t,.0,112,{st:.010,d:.28}));L.b.anima(junta(humo(t,.34,{d:.55,st:.016}),i=>({c:.95,o:1-.45*ss(t,.96,1.2),y:4*Math.sin(t*4+i)})));L.q.anima(sIn(t,.78,96,{d:.24}));L.c.anima(junta(i=>{const u=lin(t,.90+i*.012,1.04+i*.012);return{o:sm(u*3),z:(1-exO(u))*520,b:(1-u)*22}},i=>({c:1.06+.5*pulso(t,1.06,.03,.16)})));
  const q=ss(t,.9,1.06);e.luz(mix(.70,.80,q)*(1+.5*pulso(t,1.02,.03,.16)),1);p.fu.desp.value=Math.max(.45,0);return[e.render(),{vin:.58,glow:.18}]};
 e.hueco=()=>proyecta(e.L.c.L[5])}
/* ───────── O · ¿un entierro de alguien que no ha ido al tuyo? ───────── */
{const e=S.O=nueva();const p=new Plano('O',{...Ci,cx:CX.O,px:.265});const co=O.corona();e.obj(co,'detras',-260,4);
 e.lin('a',{t:'¿piensas ir a algún',px:104,x:892,y:176,z:-240,ry:-.08});e.lin('b',{...cond('ENTIERRO',760),x:888,y:432,z:-300,ry:-.08});e.lin('c',{t:'de alguien que',px:120,x:892,y:176,z:-240,ry:-.08});e.lin('d',{...cond('NO HA IDO',760),x:888,y:414,z:-300,ry:-.08});e.lin('f',{t:'al tuyo?',px:176,x:900,y:580,z:-240,ry:-.08,col:ROJ,kl:0});
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);mira({z:t*40,x:-30+t*13,ry:-.008+t*.003},t);const f=1-ss(t,2.86,3.34);
  L.a.anima(X(t,sIn(t,.0,104,{st:.010,d:.30}),1.18,.10));L.b.anima(X(t,en(t,.54,{st:.018}),1.20,.10));L.c.anima(sIn(t,1.22,120,{st:.010,d:.30}));L.d.anima(en(t,1.70,{st:.018}));L.f.anima(junta(sIn(t,2.10,186,{d:.36}),i=>({c:1.05})));
  const g=lin(t,2.14,2.40),d=g<.5;co.dib(d?'DESCANSE EN PAZ':'TÚ',Math.abs(Math.cos(g*3.1416)),d?'#3a2a7a':'#d3192c');const u=exO(lin(t,.40,.90));sit(co,1610,mix(1500,802,u),-260,.80+.03*pulso(t,2.30,.04,.2));co.rotation.y=-.08;co.rotation.z=.025*Math.sin(t*2.2)+(1-u)*.3;co.u.luz.value=1.05*f;co.u.op.value=1;
  const q=ss(t,2.0,2.5);e.luz(mix(.80,.54,q)*f,mix(1,.96,q)*f);for(const k2 of['c','d','f'])L[k2].L.forEach(m=>{m.material.uniforms.op.value*=f});p.fu.desp.value=Math.max(.45,0);return[e.render(),{vin:mix(.54,.84,q),glow:.17*f,expo:f}]}}
/* ───────── Z · rótulo ───────── */
{const e=S.Z=nueva();const o={x:960,al:'cen',z:0,kl:0,sombra:0};e.lin('p',{t:'PODCAST #1',f:'sans',px:44,y:262,tr:.30,col:ROJ,...o},'delante');e.lin('a',{...cond('CÓMO DAR CONFERENCIAS',1240),y:476,...o},'delante');e.lin('b',{...cond('QUE NADIE OLVIDA',1240),y:752,col:AMA,...o},'delante');e.lin('c',{t:'con Antonio Moar',px:104,y:900,...o},'delante');
 e.f=async k=>{const t=k/FPS,L=e.L;mira({z:t*24},t);const f=1-ss(t,3.42,3.76);const q=a0=>i=>{const u=lin(t,a0+i*.014,a0+.30+i*.014);return{o:sm(u*2)*f,b:(1-u)*20,y:(1-exO(u))*54,c:mix(.5,1,u)}};L.p.anima(q(.04));L.a.anima(q(.14));L.b.anima(q(.48));L.c.anima(junta(sIn(t,.96,104,{d:.42,st:.022}),i=>({o:f})));ren.setRenderTarget(e.rtF);ren.setClearColor(0,1);ren.clear();ren.render(e.delante,cam);return[e.rtF.texture,{vin:0,glow:.20,grano:.012}]}}
/* ───────── línea de tiempo ───────── */
const TR=[{b:'B',a:'A',d:-6,n:11,modo:5,q:[.2,.5,0,0]},{b:'C',a:'B',d:-4,n:10,modo:2,f:()=>S.B.foco(),r:.018},{b:'D',a:'C',d:-4,n:9,modo:6,q:[0,1,0,0]},{b:'E',a:'D',d:-6,n:11,modo:7,sem:4},{b:'F',a:'E',d:-5,n:10,modo:2,f:()=>S.E.hueco(),r:.016},{b:'G',a:'F',d:-5,n:12,modo:8},{b:'H',a:'G',d:-5,n:12,modo:9,sem:2},{b:'I',a:'H',d:-6,n:13,modo:10},{b:'J',a:'I',d:-4,n:10,modo:11},{b:'L',a:'K',d:-4,n:9,modo:1,sem:3,q:[1,0,0,0]},{b:'M',a:'L',d:-3,n:9,modo:6,q:[-1,0,0,0]},{b:'O',a:'N',d:-7,n:11,modo:2,f:()=>S.N.hueco(),r:.022}].map(x=>({...x,i:F0[x.b]+x.d}));
const CR={i:F0.K,n:16};let rtC=null,rtD=null,cC_=false;
const quien=g=>{let r='A';for(const k in F0)if(g>=F0[k])r=k;return r},local=(s,g)=>g-F0[s];
window.DUR=DUR_F/FPS;window.F0=F0;
const mezO=(a,b,u)=>{const r={};for(const k of new Set([...Object.keys(a),...Object.keys(b)])){const d={vin:.8,glow:.16,niebla:0,flash:0,nc:[.46,.2,.24],expo:1,grano:.022,ca:.0009}[k];const x=a[k]??d,y=b[k]??d;r[k]=Array.isArray(x)?x.map((v,i)=>mix(v,y[i],u)):mix(x,y,u)}return r};
window.cuadro=async g=>{const tr=TR.find(x=>g>=x.i&&g<x.i+x.n);let A,B,o;
 if(tr){const p=(g-tr.i+.5)/tr.n;[A,o]=await S[tr.a].f(local(tr.a,g));let q=tr.q||[.5,.5,0,0];if(tr.modo===2){const h=tr.f();q=[h[0],h[1],tr.r,Math.log(2.2/tr.r)]}if(tr.modo===8)q=[0,S.F.linea(),0,0];const[B1,o2]=await S[tr.b].f(local(tr.b,g));B=B1;o={...mezO(o,o2,sm(p)),modo:tr.modo,p,sem:tr.sem||1,q}}
 else if(g>=CR.i&&g<CR.i+CR.n){if(!rtC){rtC=nuevoRT(W,H);rtD=nuevoRT(W,H)}if(!cC_){const[a]=await S.J.f(LEN.J-1);copiaT(a,rtC);cC_=true}const[b,o2]=await S.K.f(local('K',g));o=o2;A=cristal(rtC.texture,b,(g-CR.i+.6)/CR.n,rtD,1574-960,540-226)}
 else{const s=quien(g);[A,o]=await S[s].f(local(s,g))}
 acaba(A,B,{...o,expo:(o.expo??1)*1.07,t:g/FPS});limpia()};
const cop=pase(`varying vec2 vUv;uniform sampler2D t;void main(){gl_FragColor=texture2D(t,vUv);}`,{t:{value:null}});const copiaT=(s,d)=>{cop.u.t.value=s;cop.a(d)};
const out=document.createElement('canvas');const ox=out.getContext('2d');
window.captura=async(t,s=1,q=.95)=>{await window.cuadro(Math.round(t*FPS));out.width=W*s;out.height=H*s;ox.drawImage(ren.domElement,0,0,W*s,H*s);return out.toDataURL('image/jpeg',q).split(',')[1]};
window.listo=true;
