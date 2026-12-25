// Intro del podcast con John Prime. Una escena por frase; t = segundos desde el inicio de la frase. Nadie se queda congelado: fuera de rango, la imagen va y vuelve (pp).
import {T,W,H,FPS,C,cl,mix,lin,sm,ss,exO,cuO,cuI,io,atras,rnd,pulso,ren,cam,Plano,Linea,Escena,mira,acaba,limpia,ola,junta,apaga,aCamara,cae,humo,tarjeta,lienzo,ajusta,proyecta,hex,pase,cristal,nuevoRT,CREMA,ROJO,TINTA} from './motor.js';
import * as O from './objetos.js';import * as Lm from './laminas.js';import {tiendas} from './tiendas.js';
const F0={A:0,B:154,C:251,D:321,F:515,G:587,H:646,I:747,J:893,K:959,L:1058,M:1188,N:1415,Z:1530},DUR_F=1682,AMA=O.AMA,AQUA='#a6ecff';
await Promise.all(["700 40px 'Bodoni 72'","italic 500 40px 'Bodoni 72'","40px 'HelveticaNeue-CondensedBlack'","800 40px Inter","300 40px 'Helvetica Neue'"].map(f=>document.fonts.load(f,'aé€'))).catch(()=>0);
const mezV=(v,a,b,u)=>v.set(mix(a[0],b[0],u),mix(a[1],b[1],u),mix(a[2],b[2],u)), pp=(k,n)=>{const m=2*(n-1);k=((k%m)+m)%m;return k<n?k:m-k};
const N_={A:154,B1:35,B2:54,C:70,D1:16,D2:178,F:72,G:59,H:82,I:146,J:80,K:99,L:130,M1:22,M2:78,M3:118,N:88};
const S={};
const nueva=()=>{const e=new Escena();e.L={};e.lin=(k,o,capa='detras')=>{const l=new Linea(o);e[capa].add(l.g);return e.L[k]=l};e.pon=p=>{e.pared.clear();e.pers.clear();e.pared.add(p.pared);e.pers.add(p.pers);e.P=p};e.luz=(p,f=p)=>{e.P.pu.luz.value=p;e.P.fu.luz.value=f};e.va=async(p,k)=>{e.pon(p);await p.carga(pp(k,N_[p.id]))};e.obj=(o,capa,z)=>{e[capa].add(o);if(z!==undefined)sit(o,960,540,z);return o};return e};
// coloca un objeto por su posición aparente en pantalla (px) a la profundidad z
const sit=(o,x,y,z,s=1)=>{const k=(C-z)/C;o.position.set((x-W/2)*k,(H/2-y)*k,z);o.scale.setScalar(k*s);return o};
const en=(t,a,{st=.022,y=80,d=.24}={})=>i=>{const u=lin(t,a+i*st,a+d+i*st);return{o:sm(u*2.4),y:(1-exO(u))*y,b:(1-u)*18,c:mix(.45,1,u)}};
const cambio=(l,t,a=1)=>(i,n)=>{const q=i};
const serifIn=(t,a,px,o={})=>ola(t,a,{d:.40,st:.018,...o})(px);
const cF=1357,cC=1408; // centro de la cara en el plano medio y en el primer plano (px de 2560)
/* ───────── A · 400.000 pymes sin relevo ───────── */
{const e=S.A=nueva();const p=new Plano('A',{cx:cF,cy:392,px:.27,py:.37,w:1880});
 e.lin('a',{t:'no hay',px:138,x:1016,y:236,z:-240,ry:-.08});e.lin('b',{t:'RELEVO',f:'cond',px:ajusta('RELEVO','cond',800),x:1014,y:596,z:-320,ry:-.08});e.lin('c',{t:'generacional',px:148,x:1016,y:762,z:-240,ry:-.08,col:ROJO,kl:0});
 e.lin('d',{t:'de estas',px:138,x:1016,y:300,z:-240,ry:-.08});e.lin('n',{t:'400.000',chars:'0123456789.',f:'sans',px:190,x:1414,y:580,z:-340,al:'cen',ry:-.08,col:AMA,kl:0});
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);mira({z:t*46,x:-34+t*18,y:6-t*3,ry:-.008+t*.004},t);
  L.a.anima(junta(serifIn(t,.02,138),apaga(t,1.98,.2)));L.b.anima(junta(en(t,.36,{st:.028,y:90}),apaga(t,2.02,.2)));L.c.anima(junta(serifIn(t,.98,148,{st:.022}),apaga(t,2.05,.2)));
  L.d.anima(junta(serifIn(t,2.20,138),apaga(t,3.36,.14)));let n=Math.round(400000*io(lin(t,2.44,3.14))/1000)*1000;L.n.pon(n>=1000?(n/1000|0)+'.000':'0');L.n.g.scale.setScalar(L.n.k*(1+.10*lin(t,2.4,3.5)));L.n.anima(i=>({o:ss(t,2.40,2.54),b:12*(1-ss(t,2.40,2.66)),c:1+.5*Math.exp(-Math.max(0,t-3.14)*7)*(t>3.14?1:0)}));
  const on=ss(t,-.10,.14),g=ss(t,2.3,2.7);e.luz(on*mix(.86,.62,g)*(1+.35*pulso(t,3.14,.03,.14)),mix(.5,1,on));p.fu.rim.value=.55;return[e.render(),{vin:.50,glow:.14}]};
 e.hueco=()=>proyecta(e.L.n.L[2]);
 // la calle
 const g=S.T=nueva();g.lin('a',{t:'pymes cuyos dueños',px:116,x:960,y:112,al:'cen',z:0,kl:0,sombra:.7},'delante');g.lin('b',{t:'SE JUBILAN',f:'cond',px:ajusta('SE JUBILAN','cond',1060),x:960,y:1010,al:'cen',z:0,kl:0,sombra:.75},'delante');
 const ps=Lm.persiana(2900,1700);g.obj(ps,'delante',300);const fondo=pase(`varying vec2 vUv;uniform sampler2D t;void main(){gl_FragColor=texture2D(t,vUv);}`,{t:{value:null}});g.fondo=fondo;
 g.f=async k=>{const t=k/FPS,u=t-3.34,L=g.L;const rt=tiendas(u,[.80,1.16,1.02,.90,1.26]);mira({z:u*16},t);
  L.a.anima(junta(serifIn(t,3.42,116,{st:.018}),i=>({c:1.05})));L.b.anima(junta(en(t,4.26,{st:.024,y:90}),i=>({c:1.05})));ps.u.b.value=1.02*Math.pow(lin(t,4.86,5.10),1.6)||0;ps.visible=t>4.84;
  ren.setRenderTarget(g.rtF);ren.clear();fondo.u.t.value=rt.texture;fondo.a(g.rtF);ren.setRenderTarget(g.rtF);ren.render(g.delante,cam);return[g.rtF.texture,{vin:.75,glow:.20}]}}
/* ───────── B · venderían su compañía por un euro ───────── */
{const e=S.B=nueva();const p1=new Plano('B1',{cx:cF,cy:392,px:.725,py:.37,w:1880}),p2=new Plano('B2',{cx:cF,cy:392,px:.725,py:.385,w:1560});
 e.lin('a',{t:'muchos',px:128,x:1118,y:196,z:-240,al:'der',ry:.08});e.lin('a2',{t:'empresarios',px:146,x:1118,y:346,z:-240,al:'der',ry:.08});
 e.lin('b',{t:'venderían su',px:136,x:1076,y:190,z:-240,al:'der',ry:.08});e.lin('c',{t:'SU',f:'cond',px:252,x:-3000,y:520,z:-320,al:'der',ry:.08});e.lin('c2',{t:'COMPAÑÍA',f:'cond',px:ajusta('COMPAÑÍA','cond',860),x:1080,y:540,z:-320,al:'der',ry:.08});
 e.lin('d',{t:'por un',px:160,x:900,y:200,z:-240,al:'der',ry:.08});e.lin('f',{t:'EURO',f:'cond',px:ajusta('EURO','cond',600),x:1070,y:940,z:-300,al:'der',ry:.08,col:AMA,kl:0});
 const ps=Lm.persiana(2900,1700);e.obj(ps,'delante',300);const mo=O.moneda(150);e.ante=dst=>{if(mo.g.visible)mo.pinta(dst)};
 e.f=async k=>{const t=k/FPS,L=e.L;const p=k<35?p1:p2;await e.va(p,k<35?k:k-35);if(k<35)mira({z:t*58,x:30-t*22,ry:.008-t*.004},t);else mira({z:(t-1.17)*70,x:26-(t-1.17)*20,ry:.008-(t-1.17)*.004},t);
  ps.u.b.value=1.02*(1-Math.pow(lin(t,0,.30),1.5));ps.visible=t<.30;
  L.a.anima(junta(serifIn(t,.10,128),apaga(t,1.02,.14)));L.a2.anima(junta(serifIn(t,.42,158),apaga(t,1.04,.13)));
  L.b.anima(junta(serifIn(t,1.17,136,{d:.34,st:.05}),apaga(t,2.30,.16)));L.c.anima(junta(en(t,1.70,{st:.03}),apaga(t,2.33,.16)));L.c2.anima(junta(en(t,1.80,{st:.022}),apaga(t,2.35,.16)));
  L.d.anima(serifIn(t,2.36,158,{d:.32}));L.f.anima(i=>({o:0}));
  const g=mo.g;g.visible=t>2.34;if(g.visible){const a=exO(lin(t,2.36,2.80)),z=Math.pow(lin(t,2.95,3.20),2.0);const zz=mix(120,1745,z),kx=(C-zz)/C;g.position.set(mix(790,960,sm(z*1.3))*kx-960*kx,(540-mix(560,540,z))*kx,zz);g.rotation.y=(1-a)*7.5+.25*Math.sin(t*3)*(1-z);g.rotation.x=.12*(1-z);g.scale.setScalar(1.28*a+.01)}
  const q=ss(t,2.3,2.6);e.luz(mix(.86,.55,q),1);p.fu.rim.value=.6;return[e.render(),{vin:.66,glow:.16}]}}
/* ───────── C · la trampa: el pasivo laboral ───────── */
{const e=S.C=nueva();const p=new Plano('C',{cx:cC,cy:462,px:.715,py:.415,w:1960});
 e.lin('a',{t:'la',px:142,x:196,y:210,z:-240,ry:.08});e.lin('b',{t:'TRAMPA',f:'cond',px:ajusta('TRAMPA','cond',860),x:190,y:588,z:-320,ry:.08,col:ROJO,kl:0});
 e.lin('c',{t:'te comes el',px:138,x:300,y:200,z:-240,ry:.08});e.lin('d',{t:'PASIVO',f:'cond',px:ajusta('PASIVO','cond',760),x:296,y:512,z:-320,ry:.08});e.lin('d2',{t:'LABORAL',f:'cond',px:ajusta('LABORAL','cond',760),x:296,y:806,z:-320,ry:.08,col:ROJO,kl:0});
 const mo=O.moneda(150);e.ante=dst=>{if(mo.g.visible)mo.pinta(dst)};const Pa=[...Array(11)].map((_,i)=>{const m=tarjeta(O.papel(O.PASIVO[i%6],i),i<7?300:430,i<7?400:573);m.userData={i};e[i<7?'detras':'delante'].add(m);return m});const gr=tarjeta(O.papel('PASIVO LABORAL',3),2700,3600);e.delante.add(gr);
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);mira({z:t*52,x:32-t*20,ry:.008-t*.004},t);
  const g=mo.g;g.visible=t<.30;if(g.visible){const u=lin(t,0,.30),zz=1738+u*120,kx=(C-zz)/C;g.position.set(-u*u*330,-u*u*90,zz);g.rotation.y=u*1.9;g.scale.setScalar(1.28)}
  L.a.anima(junta(serifIn(t,.02,142,{d:.3}),apaga(t,1.10,.14)));L.b.anima(junta(en(t,.10,{st:.024,y:-90}),i=>({c:1.05+.5*pulso(t,.40,.03,.14)}),apaga(t,1.12,.14)));
  L.c.anima(serifIn(t,1.02,138,{d:.34}));L.d.anima(en(t,1.36,{st:.020}));L.d2.anima(junta(en(t,1.72,{st:.020}),i=>({c:1.08})));
  Pa.forEach((m,i)=>{const fr=i>=7,a=(fr?1.0:.62)+rnd(i*3)*(fr?.85:1.1),d=fr?.62:1.15,u=(t-a)/d;m.visible=u>0&&u<1;if(!m.visible)return;const z=fr?520+i*20:-470-i*22;sit(m,[140,1010,560,820,330,690,1080,30,1840,60,1700][i],mix(-420,1500,u*(.6+.4*u)),z);m.rotation.set(.5*Math.sin(u*6+i),.7*Math.sin(u*5+i*2),(rnd(i)-.5)*1.2+u*.9);m.u.blur.value=fr?26:2;m.u.luz.value=fr?.9:.50});
  {const u=lin(t,2.04,2.36);gr.visible=u>0;sit(gr,mix(3300,980,exO(u)*.55+u*.45),mix(-900,520,u),420,.86);gr.rotation.z=mix(-.75,-.14,u);gr.u.blur.value=10}
  const tr=ss(t,.12,.36);e.luz(mix(.9,.52,tr)*(1+.4*pulso(t,.40,.03,.14)),1);mezV(p.pu.tinte.value,[1,1,1],[1.7,.55,.72],tr*(1-.4*ss(t,1.0,1.4)));p.fu.rim.value=.6;return[e.render(),{vin:mix(.52,.9,tr),glow:.16}]}}
/* ───────── D · Fórmula 1, 350 km/h, te estampas ───────── */
{const e=S.D=nueva();const p1=new Plano('D1',{cx:cC,cy:462,px:.28,py:.415,w:1880}),p2=new Plano('D2',{cx:cF-20,cy:392,px:.265,py:.375,w:1880});
 e.lin('a',{t:'una',px:142,x:1262,y:220,z:-240,ry:-.08});e.lin('b',{t:'STARTUP',f:'cond',px:ajusta('STARTUP','cond',590),x:1258,y:478,z:-320,ry:-.08});e.lin('c',{t:'es como pilotar',px:96,x:1260,y:616,z:-240,ry:-.08});
 e.lin('d',{t:'FÓRMULA 1',f:'cond',px:ajusta('FÓRMULA 1','cond',690),x:1160,y:690,z:-320,ry:-.08});
 e.lin('n',{t:'350',chars:'0123456789',f:'sans',px:335,x:1478,y:560,z:-340,al:'cen',ry:-.08,kl:0,sombra:.85});e.lin('k',{t:'km/h',px:160,x:1600,y:730,z:-240,al:'cen',ry:-.08,col:AMA,kl:0});
 e.lin('q',{t:'en la curva',px:150,x:1480,y:236,z:-240,al:'cen',ry:-.08,kl:0,sombra:.85});e.lin('x',{t:'TE',f:'cond',px:290,x:1130,y:450,z:-280,ry:-.08,col:ROJO,kl:0});e.lin('y',{t:'ESTAMPAS',f:'cond',px:ajusta('ESTAMPAS','cond',650),x:1126,y:740,z:-280,ry:-.08,col:ROJO,kl:0});
 const se=O.semaforo();e.obj(se,'detras');const ve=Lm.velocidad(2*W*1.4,2*H*1.4);e.detras.add(ve);ve.renderOrder=-1;ve.position.z=-360;const gt=O.grietas();sit(gt,960,540,60);e.delante.add(gt);const gr=tarjeta(O.papel('PASIVO LABORAL',3),2700,3600);e.delante.add(gr);let ns=-1;
 e.f=async k=>{const t=k/FPS,L=e.L,a=k<16,p=a?p1:p2;await e.va(p,a?k:k-16);const g=ss(t,2.6,3.2),cu=ss(t,4.95,5.75),cr=t>5.96?Math.exp(-(t-5.96)*5.5):0,vb=g*(1-ss(t,5.94,5.98))*(3+7*lin(t,2.7,4.9));
  mira({z:(a?t*50:10+t*24)+g*46+110*cr,x:-24+t*8+vb*Math.sin(t*61)*.8+cr*46*Math.sin(t*70),y:vb*Math.sin(t*73+1)+cr*34*Math.sin(t*83),rz:-.085*cu*(1-ss(t,5.94,6.02))+.03*cr*Math.sin(t*60),ry:-.006+t*.001},t);
  {const u=lin(t,0,.26);gr.visible=u<1&&k<9;sit(gr,mix(980,-1700,u*u*.6+u*.4),mix(520,1500,u),420,.86);gr.rotation.z=mix(-.14,.5,u);gr.u.blur.value=10}
  L.a.anima(junta(serifIn(t,.06,142,{d:.3}),apaga(t,1.16,.16)));L.b.anima(junta(en(t,.10,{st:.018}),apaga(t,1.18,.16)));L.c.anima(junta(serifIn(t,.62,112,{st:.014,d:.34}),apaga(t,1.24,.16)));
  se.visible=t>1.26&&t<2.86;if(se.visible){const n=t>2.56?0:Math.floor(cl((t-1.46)/.21,0,5)+.999*(t>1.46?1:0));const nn=Math.min(5,n);if(nn!==ns){se.dib(nn);ns=nn}sit(se,1500,mix(-60,250,exO(lin(t,1.26,1.60))),-300,.70);se.rotation.y=-.08;se.u.op.value=1-ss(t,2.70,2.84);se.u.luz.value=1.15}
  L.d.anima(junta(en(t,1.46,{st:.028}),apaga(t,2.52,.18)));
  const v=Math.round(350*Math.pow(lin(t,2.62,3.52),.8));L.n.pon(String(v));L.n.g.scale.setScalar(L.n.k*(1+.10*lin(t,2.7,5)));L.n.anima(junta(i=>({o:ss(t,2.60,2.74),b:14*(1-ss(t,2.6,2.9)),x:g*3*Math.sin(t*90+i),c:1+.4*pulso(t,3.52,.03,.16)}),i=>{const u=lin(t,5.84,5.96);return{o:1-u,x:-600*u*u,b:30*u}}));
  L.k.anima(junta(serifIn(t,3.42,150,{d:.36}),i=>({x:g*3*Math.sin(t*84),o:1-ss(t,5.84,5.94)})));L.q.anima(junta(serifIn(t,5.02,150,{d:.34}),apaga(t,5.86,.08)));
  const go=(a0)=>i=>{const u=lin(t,a0,a0+.10);return{o:sm(u*3),x:(1-u)*-900+cr*20*Math.sin(t*80+i*2),b:(1-u)*30,c:1.1,rz:t>5.98?(rnd(i*5)-.5)*.16*(1-cr*.4):0,y:t>5.98?(rnd(i*9)-.5)*34:0}};L.x.anima(go(5.90));L.y.anima(go(5.98));
  const cg=lin(t,5.98,6.20);gt.visible=cg>0;if(cg>0&&cg<=1&&e.cg!==cg){gt.dib(exO(cg),1290,470);e.cg=cg}
  ve.visible=g>0;ve.u.op.value=g*(t>5.96?.22:.80);ve.u.d.value=t*1.1+3.2*Math.pow(Math.max(0,t-2.6),1.5);ve.u.cur.value=cu*.55*(1-ss(t,5.94,6));ve.u.f.value.set(-.40,.16);
  const lu=se.visible&&t<2.56?ss(t,1.5,2.4):0;e.luz(mix(.88,.30,g)*(1+.7*pulso(t,5.97,.02,.12)),1);mezV(p.pu.tinte.value,[1,1,1],[1.55,.62,.80],Math.max(lu,.6*ss(t,5.94,6)));p.fu.rim.value=mix(.55,1.0,g);
  return[e.render(),{vin:mix(.52,.95,g),glow:mix(.16,.26,g),flash:.42*pulso(t,5.96,.02,.09),ca:.0009+.004*cr}]}}
/* ───────── F · facturar mucho y no ganar nada ───────── */
{const e=S.F=nueva();const p=new Plano('F',{cx:cF,cy:392,px:.26,py:.38,w:1700});const px=ajusta('FACTURAR','cond',790);
 e.lin('a',{t:'¿de qué te sirve',px:116,x:1010,y:176,z:-240,ry:-.08});e.lin('b0',{t:'FACTURAR',f:'cond',px,x:1006,y:498,z:-322,ry:-.08,col:'#6d6483',kl:0,sombra:0});e.lin('b',{t:'FACTURAR',f:'cond',px,x:1006,y:498,z:-320,ry:-.08,col:AMA,kl:0});e.lin('c',{t:'mucho',px:160,x:1010,y:650,z:-240,ry:-.08});
 e.lin('d',{t:'si no ganas',px:124,x:1010,y:660,z:-240,ry:-.08});e.lin('f',{t:'NADA?',f:'cond',px:ajusta('NADA?','cond',640),x:1080,y:980,z:-280,ry:-.08,col:ROJO,kl:0});
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);mira({z:t*62,x:-26+t*18,ry:-.008+t*.004},t);
  L.a.anima(serifIn(t,.02,116,{st:.014}));const dr=io(lin(t,1.70,2.12)),s=en(t,.72,{st:.020});L.b0.anima(junta(s,i=>({o:.95*ss(t,1.6,1.75)})));L.b.anima(junta(s,i=>{const ola_=.03*Math.sin(t*14+i*1.3)*(dr>0&&dr<1?1:0);return{corte:[0,1,.40-.86*dr+ola_,1],o:dr>=1?0:1}}));
  L.c.anima(junta(serifIn(t,1.16,160,{d:.34}),apaga(t,1.62,.12)));L.d.anima(serifIn(t,1.66,124,{d:.3,st:.012}));L.f.anima(junta(en(t,1.94,{st:.016,d:.18}),i=>({c:1.08})));
  const q=ss(t,1.7,2.1);e.luz(mix(.88,.58,q),1);mezV(p.pu.tinte.value,[1,1,1],[1.5,.6,.78],q);p.fu.rim.value=.55;return[e.render(),{vin:mix(.52,.85,q),glow:.16}]}}
/* ───────── G · gimnasio no, longevidad ───────── */
{const e=S.G=nueva();const p=new Plano('G',{cx:cC,cy:462,px:.715,py:.415,w:1960});
 e.lin('a',{t:'no hables de',px:124,x:130,y:200,z:-240,ry:.08});e.lin('b',{t:'gimnasio',f:'sans',px:196,x:122,y:390,z:-240,ry:.08});e.lin('c',{t:'habla de',px:140,x:130,y:210,z:-240,ry:.08});e.lin('d',{t:'LONGEVIDAD',f:'cond',px:ajusta('LONGEVIDAD','cond',930),x:124,y:520,z:-320,ry:.08,col:AMA,kl:0});
 const ra=tarjeta(lienzo(64,8,g=>{g.fillStyle='#ff2d3f';g.fillRect(0,0,64,8)}),1,1);e.detras.add(ra);const pu=O.pulsoL();sit(pu,960,690,-420,1.06);e.detras.add(pu);
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);mira({z:t*66,x:30-t*20,ry:.008-t*.004},t);
  L.a.anima(junta(serifIn(t,.0,124,{st:.014,d:.34}),apaga(t,.84,.14)));L.b.anima(junta(serifIn(t,.34,196,{d:.34,st:.02}),t>.70?cae(.70+(t-.70)*2.1,.70,{px:170,d:.62}):()=>({})));
  {const u=exO(lin(t,.50,.66)),k2=(C+230)/C,w=L.b.ancho*u;ra.visible=t>.50&&t<.82;ra.scale.set(Math.max(1,w+26)*k2,14*k2,1);ra.position.set((108-960+w/2)*k2,(540-332)*k2,-230);ra.rotation.y=.08;ra.rotation.z=.015;ra.u.op.value=1-ss(t,.72,.82);ra.u.luz.value=1.5}
  L.c.anima(serifIn(t,.88,140,{d:.34}));const ex=exO(lin(t,1.10,1.9));L.d.anima((i,n)=>{const u=lin(t,1.10+i*.020,1.32+i*.020);return{o:sm(u*2.4),b:(1-u)*18,x:-(1-ex)*i*34,c:mix(.5,1.05,u)}});pu.dib(1.06*lin(t,.92,1.92),'#ffffff');pu.visible=t>.92;
  const q=ss(t,.86,1.2);e.luz(mix(.80,.70,q),1);p.fu.rim.value=.6;return[e.render(),{vin:.64,glow:.20}]}}
/* ───────── H · to-do list → un drama ───────── */
const GEN={cx:1280,cy:700,px:.5,py:.5,w:2360};
{const e=S.H=nueva();const p=new Plano('H',GEN);
 e.lin('a',{t:'nosotros',px:92,x:408,y:104,z:-500,kl:0});e.lin('a2',{t:'vamos con',px:92,x:408,y:204,z:-500,kl:0});e.lin('d',{t:'DRAMA',f:'cond',px:ajusta('DRAMA','cond',640),x:962,y:500,z:-520,al:'cen',kl:0});e.lin('c',{t:'eso es un',px:128,x:955,y:200,z:-500,al:'cen',kl:0});
 const li=O.lista();e.detras.add(li);const te=Lm.telon(3300,1900);te.position.z=-545;te.renderOrder=5;e.detras.add(te);[e.L.d,e.L.c].forEach(l=>{l.g.traverse(m=>m.renderOrder=8)});const tf=Lm.telon(2600,1500);tf.position.z=260;e.delante.add(tf);
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k-11);mira({z:20+t*34,x:-10+t*8,y:10-t*3},t);const cae_=ss(t,2.28,2.56);
  L.a.anima(junta(serifIn(t,.04,112,{d:.34}),apaga(t,2.10,.16)));L.a2.anima(junta(serifIn(t,.26,112,{d:.34}),apaga(t,2.12,.16)));
  const u=exO(lin(t,.42,.80));li.visible=t>.42&&t<2.62;sit(li,1075,mix(-420,322,u),-520,.98);li.rotation.z=.035+.05*Math.sin(t*5)*Math.exp(-Math.max(0,t-.7)*2.4);li.rotation.y=-.10;if(li.visible)li.dib(lin(t,.70,2.0));li.u.luz.value=1.12;
  te.visible=t>2.26;te.u.c.value=io(lin(t,2.26,2.60));te.u.t.value=t;te.u.luz.value=1.05;te.u.foco.value.set(.5,.56,.62);
  L.c.anima(junta(serifIn(t,2.42,128,{d:.26,st:.012}),i=>({c:1.05})));L.d.anima(junta(en(t,2.60,{st:.02,d:.18,y:70}),i=>({c:1.08})));
  tf.visible=t>3.02;tf.u.c.value=io(lin(t,3.02,3.36));tf.u.t.value=t;tf.u.foco.value.set(.5,.5,1.1);tf.u.luz.value=.9;
  const on=ss(t,-.05,.12);e.luz(on*mix(.92,.8,cae_),mix(.6,.94,on));p.fu.rim.value=.7;return[e.render(),{vin:mix(.52,.8,cae_),glow:.16}]}}
/* ───────── I · tres sprints y fuera Pepe ───────── */
{const e=S.I=nueva();const p=new Plano('I',{cx:cC-10,cy:462,px:.275,py:.415,w:1880});
 e.lin('a',{t:'cuando ves',px:138,x:1066,y:196,z:-240,ry:-.06});e.lin('b',{t:'que no tira',px:138,x:1066,y:196,z:-240,ry:-.06});e.lin('f',{t:'FUERA',f:'cond',px:ajusta('FUERA','cond',760),x:1084,y:460,z:-300,ry:-.08,col:ROJO,kl:0});e.lin('g',{t:'PEPE',f:'cond',px:ajusta('PEPE','cond',750),x:1084,y:872,z:-300,ry:-.08,kl:0});
 const sp=O.sprints();e.detras.add(sp);const pe=O.pepe(),gp=new T.Group();gp.add(pe);pe.position.y=-450;e.detras.add(gp);const tf=Lm.telon(2600,1500);tf.position.z=260;e.delante.add(tf);
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);mira({z:t*30,x:-28+t*12,ry:-.006+t*.002},t);tf.visible=t<.34;tf.u.c.value=1-io(lin(t,0,.34));tf.u.t.value=t+3.36;tf.u.foco.value.set(.5,.5,1.1);tf.u.luz.value=.9;
  L.a.anima(junta(serifIn(t,.10,138,{d:.36}),apaga(t,1.72,.16)));L.b.anima(junta(serifIn(t,1.90,138,{d:.36}),apaga(t,3.92,.10)));
  const fu=lin(t,3.98,4.24),x=[lin(t,2.05,2.25),lin(t,2.55,2.75),lin(t,3.05,3.25)];sp.visible=t>.38&&fu<1;if(sp.visible)sp.dib([lin(t,.42,.80),lin(t,.66,1.04),lin(t,.90,1.28)],x);sit(sp,1362,444+fu*fu*900,-300,.755);sp.rotation.y=-.06;sp.rotation.z=.25*fu;sp.u.op.value=1-ss(fu,.5,1);sp.u.luz.value=1.1;
  // Pepe cuelga del techo; en «fuera» sale disparado hacia arriba y hacia la cámara
  const en_=exO(lin(t,1.30,1.72)),os=.075*Math.sin((t-1.3)*4.6)*Math.exp(-Math.max(0,t-1.4)*.55)+.03*Math.sin(t*2.1),pl=lin(t,3.98,4.30);gp.visible=t>1.28&&pl<1;const zz=mix(-220,900,pl*pl);sit(gp,mix(1708,1860,pl),mix(-760,-40,en_)-26*ss(t,3.55,3.95)*-1-(pl*pl*1500),zz,.70);gp.rotation.z=os-1.5*pl*pl;gp.rotation.y=-.25+.3*Math.sin(t*1.7)+3*pl;pe.u.blur.value=30*pl*pl;pe.u.luz.value=mix(1.08,.8,ss(t,2.9,3.6));
  L.f.anima(junta(en(t,4.02,{st:.018,d:.18,y:-110}),i=>({c:1.08+.4*pulso(t,4.12,.03,.14)})));L.g.anima(junta(en(t,4.20,{st:.024,d:.2,y:110}),i=>({c:1.05})));
  const q=ss(t,2.0,3.3),g=ss(t,3.98,4.1);e.luz(mix(.86,.60,q)*(1+.4*pulso(t,4.05,.03,.14)),1);mezV(p.pu.tinte.value,[1,1,1],[1.6,.55,.74],Math.max(q*.6,g));p.fu.rim.value=.55;return[e.render(),{vin:mix(.52,.82,q),glow:.16}]}}
/* ───────── J · si todo pasa por ti, no escalas ───────── */
{const e=S.J=nueva();const p=new Plano('J',{cx:cF-8,cy:430,px:.5,py:.44,w:2240});
 e.lin('a',{t:'si todo',px:124,x:96,y:124,z:-240,kl:0});e.lin('b',{t:'pasa por ti',px:124,x:1836,y:124,z:-240,al:'der',kl:0});e.lin('c',{t:'NO',f:'cond',px:430,x:120,y:760,z:-260,col:ROJO,kl:0});e.lin('d',{t:'ESCALAS',f:'cond',px:ajusta('ESCALAS','cond',640),x:1846,y:700,z:-260,al:'der',col:ROJO,kl:0});
 const re=O.red();sit(re,960,540,-330);e.detras.add(re);
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);mira({z:t*62,x:-8+t*8,y:8-t*8},t);const ro=ss(t,1.60,1.78);re.dib(t,.06+t*1.05,ro,960,430);re.u.op.value=1-.75*ss(t,1.70,1.85);
  L.a.anima(serifIn(t,.02,124,{d:.34}));L.b.anima(serifIn(t,.52,124,{d:.34}));L.c.anima(junta(en(t,1.68,{st:.03,d:.18}),i=>({c:1.08})));L.d.anima(junta(en(t,1.76,{st:.022,d:.18}),i=>({c:1.08,y:-i*9+27})));
  e.luz(mix(.70,.54,ro),1);mezV(p.pu.tinte.value,[1,1,1],[1.6,.55,.74],ro);p.fu.rim.value=.7;return[e.render(),{vin:.75,glow:.20}]}}
/* ───────── K · más humanoides que humanos ───────── */
{const e=S.K=nueva();const p=new Plano('K',GEN);e.lin('a',{t:'habrá más',px:108,x:955,y:112,z:-480,al:'cen',kl:0});e.lin('b',{t:'HUMANOIDES',f:'cond',px:ajusta('HUMANOIDES','cond',960),x:955,y:326,z:-500,al:'cen',kl:0,col:AQUA});e.lin('c',{t:'que',px:108,x:955,y:112,z:-480,al:'cen',kl:0});e.lin('d',{t:'SERES HUMANOS',f:'cond',px:ajusta('SERES HUMANOS','cond',960),x:955,y:300,z:-500,al:'cen',kl:0});
 const ro=O.robots();const ne=tarjeta(lienzo(256,256,g=>{const q=g.createRadialGradient(128,140,10,128,140,128);q.addColorStop(0,'rgba(4,4,12,.96)');q.addColorStop(.6,'rgba(4,4,12,.88)');q.addColorStop(1,'rgba(4,4,12,0)');g.fillStyle=q;g.fillRect(0,0,256,256)}),2600,1500);ne.position.z=-600;ne.renderOrder=-2;e.detras.add(ne);
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);const oj=ss(t,2.50,2.72);mira({z:20+t*44,x:8-t*6,y:8},t);ro.mueve(t,t-.30,oj);const os=ss(t,.1,.7);ne.u.op.value=os;
  e.tras=dst=>{ro.pinta(dst);ren.setRenderTarget(dst);ren.render(e.txt,cam)};
  L.a.anima(junta(serifIn(t,.0,112,{d:.32}),apaga(t,2.36,.14)));L.b.anima(junta(en(t,.58,{st:.026}),apaga(t,2.38,.14)));L.c.anima(serifIn(t,2.48,112,{d:.3}));L.d.anima(junta(en(t,2.58,{st:.014,d:.2}),i=>({c:1.05})));
  e.luz(mix(.92,.30,os),1);mezV(p.fu.tinte.value,[1,1,1],[1.03,.92,.94],oj);p.fu.rim.value=.8;return[e.render(),{vin:.72,glow:.26}]};
 e.txt=new T.Scene();for(const l of Object.values(e.L))e.txt.add(l.g);e.ojo=()=>{const g=ro.R[3];const v=new T.Vector3(0,268,60).applyMatrix4(g.matrixWorld).project(cam);return[v.x*.5+.5,v.y*.5+.5]}}
/* ───────── L · 150 años con edad de 30 o 40 ───────── */
{const e=S.L=nueva();const p=new Plano('L',{cx:cC,cy:462,px:.715,py:.415,w:1960});
 e.lin('a',{t:'tú vas a vivir',px:132,x:120,y:160,z:-240,ry:.08});e.lin('n',{t:'150',chars:'0123456789',f:'sans',px:310,x:112,y:436,z:-300,ry:.08,kl:0,col:AMA});e.lin('y',{t:'años',px:170,x:730,y:430,z:-240,ry:.08});
 e.lin('c',{t:'con una edad biológica',px:98,x:300,y:690,z:-240,ry:.08});e.lin('d',{t:'30',f:'sans',px:190,x:524,y:884,z:-280,ry:.08,kl:0});e.lin('d2',{t:'o 40',f:'sans',px:190,x:786,y:884,z:-280,ry:.08,kl:0});const re=O.regla();e.detras.add(re);
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);mira({z:t*32,x:30-t*11,ry:.008-t*.002},t);L.a.anima(serifIn(t,.04,136,{st:.016}));const v=Math.round(80+70*io(lin(t,.70,1.90))),vv=t<.70?Math.round(80*exO(lin(t,.30,.70))):v;L.n.pon(String(vv));const w=L.n.ancho;L.n.anima(i=>({o:ss(t,.28,.44),b:12*(1-ss(t,.28,.55)),c:1+.45*pulso(t,1.90,.03,.18)}));L.n.g.scale.setScalar(L.n.k*(1+.04*pulso(t,1.90,.04,.2)));
  L.y.anima(serifIn(t,1.94,176,{d:.36}));re.dib(vv,lin(t,3.0,3.25));re.visible=t>.30;sit(re,600,530,-280,.53);re.rotation.y=.08;re.u.op.value=ss(t,.30,.5)*(1-.0);
  L.c.anima(serifIn(t,2.42,104,{st:.013}));L.d.anima(junta(en(t,2.98,{st:.04}),i=>({c:1.05})));L.d2.anima(junta(en(t,3.44,{st:.05}),i=>({c:1.05+.3*pulso(t,3.86,.04,.2)})));
  e.luz(mix(.84,.66,ss(t,.6,1.6)),1);p.fu.rim.value=.6;return[e.render(),{vin:.64,glow:.18}]}}
/* ───────── M · delfín, mar abierto, mono y árbol ───────── */
{const e=S.M=nueva();const p1=new Plano('M1',{cx:cC-20,cy:462,px:.285,py:.415,w:1880}),G2={cx:1290,cy:700,px:.5,py:.5,w:2300},p2=new Plano('M2',GEN),p3=new Plano('M3',G2);
 e.lin('a',{t:'eres un',px:150,x:1010,y:230,z:-240,ry:-.08});e.lin('b',{t:'DELFÍN',f:'cond',px:ajusta('DELFÍN','cond',800),x:1006,y:600,z:-320,ry:-.08,col:AQUA,kl:0});
 e.lin('c',{t:'navega bien a',px:124,x:955,y:106,z:-500,al:'cen',kl:0});e.lin('d',{t:'MAR ABIERTO',f:'cond',px:ajusta('MAR ABIERTO','cond',860),x:955,y:330,z:-520,al:'cen',kl:0,col:AQUA});
 e.lin('g',{t:'y ahora me estás diciendo: no,',px:84,x:955,y:150,z:-500,al:'cen',kl:0});e.lin('h',{t:'QUIERO SALIR',f:'cond',px:ajusta('QUIERO SALIR','cond',640),x:962,y:262,z:-520,al:'cen',kl:0});e.lin('h2',{t:'del agua',px:140,x:890,y:420,z:-500,al:'cen',kl:0,col:AQUA});
 e.lin('i',{t:'ser un',px:112,x:662,y:128,z:-490,kl:0});e.lin('j',{t:'MONO',f:'cond',px:ajusta('MONO','cond',350),x:658,y:300,z:-500,kl:0,col:AMA});e.lin('k',{t:'y trepar',px:104,x:662,y:128,z:-490,kl:0});e.lin('l',{t:'un ÁRBOL',f:'cond',px:ajusta('un ÁRBOL','cond',312),x:652,y:270,z:-500,kl:0,col:'#8ff07a'});
 const ag=Lm.agua(3300,1900);ag.position.z=-545;e.detras.add(ag);const af=Lm.agua(2700,1560);af.position.z=240;e.delante.add(af);const de=O.delfin();de.renderOrder=4;e.detras.add(de);const df=O.delfin();e.delante.add(df);
 const tr=O.tronco(),gt=new T.Group();tr.position.y=325;gt.add(tr);e.detras.add(gt);const Co=[0,1,2,3].map(i=>{const c=O.copa(i);c.renderOrder=[3,3,7,7][i];e.detras.add(c);return c});tr.renderOrder=4;const mo=O.mono();mo.renderOrder=6;e.detras.add(mo);const fo=O.follaje();e.delante.add(fo);for(const k of['i','j','k','l'])e.L[k].g.traverse(m=>m.renderOrder=9);
 e.f=async k=>{const t=k/FPS,L=e.L,s=k<22?0:k<100?1:2,p=[p1,p2,p3][s];await e.va(p,k-[0,22,100][s]);const t2=t-.734,t3=t-3.337;if(s===0)mira({z:t*70,x:-26+t*20,ry:-.008+t*.004},t);else if(s===1)mira({z:20+t2*40,x:6-t2*4,y:6},t);else mira({z:10+t3*24,x:-6+t3*3,y:6},t);
  L.a.anima(junta(serifIn(t,.02,150,{d:.34}),i=>({o:s?0:1})));L.b.anima(junta(en(t,.22,{st:.024}),i=>({o:s?0:1})));
  // la sala se inunda: sube el agua por delante, tapa el corte y baja
  {let n=0;if(t<.734)n=Math.pow(lin(t,.36,.72),1.5)*1.06;else n=1.06*(1-io(lin(t,.74,1.24)));af.visible=n>.005;af.u.n.value=n;af.u.den.value=mix(.72,.97,sm((n-.5)*2.4));af.u.t.value=t;af.u.olas.value=1.6}
  if(s===0){ag.visible=de.visible=df.visible=gt.visible=mo.visible=fo.visible=false;Co.forEach(c=>c.visible=false);['c','d','g','h','h2','i','j','k','l'].forEach(q=>L[q].anima(i=>({o:0})));e.luz(.86,1);p.fu.rim.value=.55;return[e.render(),{vin:.50,glow:.16}]}
  const niv=t<4.30?mix(.80,.64,ss(t,.9,1.6)):.64*(1-io(lin(t,4.34,5.36)));ag.visible=niv>.01;ag.u.n.value=niv;ag.u.t.value=t;ag.u.den.value=.80;ag.u.olas.value=1+1.6*pulso(t,2.42,.1,.4)+1.4*pulso(t,3.16,.08,.4);
  // delfín: cruza bajo el agua y salta en «mar abierto»
  {de.visible=t<4.6;let x,y,a;if(t<2.16){const u=lin(t,.80,2.16);x=mix(250,560,u);y=590+18*Math.sin(t*4);a=.04*Math.cos(t*4)+.30*ss(u,.7,1)}else if(t<3.34){const u=(t-2.16)/1.18;x=mix(560,1420,u);y=590-1660*u*(1-u);a=Math.atan2(1660*(1-2*u),860)*.86}else{const u=lin(t,3.34,4.6);x=mix(1300,560,u);y=640+14*Math.sin(t*4);a=.05*Math.cos(t*4)}
   if(de.visible){de.dib(t*(t<3.34?9:7),t>2.16&&t<3.34?1.25:.9);sit(de,x,y,-535,t<2.16?.50:t<3.34?.62:.46);if(t>=3.34)de.scale.x*=-1;de.rotation.z=t>=3.34?-a:a;de.u.luz.value=t<2.16||t>3.34?.80:1.12;de.u.op.value=(t<2.16?.92:1)*(1-ss(t,4.3,4.6))}}
  // el mismo delfín pasa pegado a la cámara y tapa el salto de plano
  {const u=lin(t,3.12,3.58);df.visible=u>0&&u<1;if(df.visible){df.dib(t*11,1.2);sit(df,mix(-2100,3900,u),mix(820,470,Math.sin(u*3.14)),520,3.5);df.rotation.z=.20-.4*u;df.u.blur.value=9}}
  L.c.anima(junta(serifIn(t,1.44,124,{d:.36,st:.014}),apaga(t,3.18,.12)));L.d.anima(junta(en(t,2.58,{st:.024}),i=>({c:1.05}),apaga(t,3.20,.12)));
  L.g.anima(junta(serifIn(t,3.42,84,{d:.34,st:.018}),apaga(t,4.24,.14)));L.h.anima(junta(en(t,4.34,{st:.016}),apaga(t,5.40,.16)));L.h2.anima(junta(serifIn(t,4.72,140,{d:.34}),apaga(t,5.42,.16)));
  // árbol: crece cuando el agua se ha ido
  const cr=io(lin(t,5.20,5.86));gt.visible=cr>0;sit(gt,1196,730,-530,1.10);gt.scale.y*=Math.max(.01,cr);gt.scale.x*=mix(.5,1,cr);Co.forEach((c,i)=>{const u=atras(lin(t,5.50+i*.07,5.90+i*.07),1.2);c.visible=t>5.50+i*.07;const bal=.02*Math.sin(t*2.2+i);sit(c,[1130,1330,1080,1420][i],[40,30,86,96][i],-528+i*3,Math.max(.01,.52*u));c.rotation.z=bal+[.1,-.1,.2,-.2][i]});
  {const u=lin(t,5.92,6.30),tp=lin(t,6.40,7.30);mo.visible=t>5.90;if(mo.visible){mo.dib(t<6.34?1.2+u*2:t*11);sit(mo,mix(780,1069,exO(u)),mix(300,508,cuO(u))-tp*250,-505,.80);mo.rotation.z=(1-exO(u))*-.7}}
  L.i.anima(junta(serifIn(t,5.84,116,{d:.3}),apaga(t,6.34,.12)));L.j.anima(junta(en(t,5.98,{st:.03,d:.2}),i=>({c:1.05}),apaga(t,6.36,.12)));L.k.anima(serifIn(t,6.44,104,{d:.3}));L.l.anima(junta(en(t,6.72,{st:.022,d:.2}),i=>({c:1.05})));
  {const u=lin(t,7.22,7.55);fo.visible=u>0;sit(fo,960,mix(2550,540,u*u*(3-2*u)),300,1.0);fo.u.blur.value=7;fo.u.luz.value=.92}
  const sel=ss(t,5.3,5.9);e.luz(mix(mix(.66,.84,ss(t,4.4,5.3)),.66,sel),1);const am=(1-ss(t,4.5,5.3));mezV(p.pu.tinte.value,[1,1,1],sel>0?[.78,1.22,.70]:[.55,1.05,1.25],Math.max(am,sel));mezV(p.fu.tinte.value,[1,1,1],[.90,1.0,1.08],am);p.fu.rim.value=.75;return[e.render(),{vin:.68,glow:.18}]}}
/* ───────── N · la única profesión ───────── */
{const e=S.N=nueva();const p=new Plano('N',{cx:cC-10,cy:462,px:.232,py:.415,w:1880});e.lin('a',{t:'¿cuál es la única',px:96,x:1140,y:120,z:-240,ry:-.06});e.lin('a2',{t:'profesión',px:142,x:1140,y:254,z:-240,ry:-.06,col:AMA,kl:0});e.lin('b',{t:'que no va a quedar',px:92,x:1140,y:120,z:-240,ry:-.06});e.lin('b2',{t:'alterada?',px:142,x:1140,y:254,z:-240,ry:-.06,col:ROJO,kl:0});
 const pa=O.panel();e.detras.add(pa);const fo=O.follaje();e.delante.add(fo);
 e.f=async k=>{const t=k/FPS,L=e.L;await e.va(p,k);mira({z:t*40,x:-26+t*14,ry:-.006+t*.003},t);{const u=lin(t,0,.30);fo.visible=u<1;sit(fo,960,mix(540,-1500,u*u*.7+u*.3),300);fo.u.blur.value=7;fo.u.luz.value=.92}
  L.a.anima(junta(serifIn(t,.12,106,{st:.012,d:.34}),apaga(t,1.60,.14)));L.a2.anima(junta(serifIn(t,.72,150,{d:.36}),apaga(t,1.63,.14)));L.b.anima(serifIn(t,1.70,106,{st:.012,d:.32}));L.b2.anima(serifIn(t,2.20,150,{st:.018,d:.32}));
  const C0=[1.40,1.54,1.68,1.82,1.96,2.24];pa.dib(t,C0);sit(pa,1510,630,-330,.88);pa.rotation.y=-.08;pa.u.luz.value=1.12;pa.visible=true;pa.u.op.value=ss(t,.02,.2);
  const q=ss(t,1.4,2.2),f=1-ss(t,2.86,3.46);e.luz(mix(.80,.52,q)*f,mix(1,.95,q)*f);pa.u.op.value*=f;for(const k2 of['b','b2'])L[k2].L.forEach(m=>{m.material.uniforms.op.value*=f});p.fu.rim.value=.55*f;return[e.render(),{vin:mix(.52,.85,q),glow:.18*f,expo:f}]}}
/* ───────── Z · tras el negro, el nombre de golpe ───────── */
{const e=S.Z=nueva();const luz=tarjeta(lienzo(512,288,g=>{const q=g.createRadialGradient(256,132,0,256,132,250);q.addColorStop(0,'rgba(74,58,190,.62)');q.addColorStop(.45,'rgba(38,28,112,.30)');q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(0,0,512,288)}),2300,1294);luz.position.z=-120;luz.renderOrder=-5;e.delante.add(luz);
 e.lin('a',{t:'JOHN PRIME',f:'cond',px:ajusta('JOHN PRIME','cond',1330),x:960,y:492,al:'cen',z:0,kl:0,sombra:0},'delante');e.lin('b',{t:'Referente n.º 1 en Nano Private Equity',px:84,x:960,y:640,al:'cen',z:0,kl:0,sombra:0,col:AMA},'delante');e.lin('c',{t:'Cómo comprar empresas por 1 €',px:72,x:960,y:806,al:'cen',z:0,kl:0,sombra:0},'delante');
 const raya=tarjeta(lienzo(8,8,g=>{g.fillStyle='#f6efe4';g.fillRect(0,0,8,8)}),1,1);e.delante.add(raya);
 e.f=async k=>{const t=k/FPS,L=e.L;mira({z:t*17},t);const f=1-ss(t,4.42,4.98),g=exO(lin(t,0,.42));
  L.a.g.scale.setScalar(L.a.k*mix(1.22,1,g));L.a.anima(i=>({o:ss(t,-.05,.05)*f,b:(1-g)*16,c:1+.75*Math.exp(-t*6)}));
  L.b.anima(junta(serifIn(t,.62,84,{d:.42,st:.010}),i=>({o:f})));const u=exO(lin(t,1.22,1.72));raya.visible=u>.01;raya.scale.set(300*u,3,1);raya.position.set(0,540-706,0);raya.u.op.value=.55*f;
  L.c.anima(junta(serifIn(t,1.42,72,{d:.42,st:.012}),i=>({o:f})));luz.u.op.value=(.62+.38*Math.exp(-t*3.2))*ss(t,-.04,.06)*f;
  ren.setRenderTarget(e.rtF);ren.setClearColor(0,1);ren.clear();ren.render(e.delante,cam);return[e.rtF.texture,{vin:0,glow:.22,grano:.014,flash:.17*Math.exp(-t*12)*f}]}}
/* ───────── línea de tiempo ───────── */
const TR=[{i:100,n:9,a:'A',b:'T',modo:2},{i:642,n:9,a:'G',b:'H',modo:1,sem:3,q:[1,0,0,0]},{i:888,n:9,a:'I',b:'J',modo:1,sem:5,q:[-1,0,0,0]},{i:1051,n:10,a:'K',b:'L',modo:2}];
const CR={i:515,n:17};let rtC=null,rtD=null,cC_=false;
const quien=g=>{if(g>=109&&g<154)return'T';let r='A';for(const k in F0)if(g>=F0[k])r=k;return r};const local=(s,g)=>g-F0[s==='T'?'A':s];
window.DUR=DUR_F/FPS;
const mezO=(a,b,u)=>{const r={};for(const k of new Set([...Object.keys(a),...Object.keys(b)])){const d={vin:.8,glow:.16,niebla:0,flash:0,nc:[.46,.2,.24],expo:1,grano:.022,ca:.0009}[k];const x=a[k]??d,y=b[k]??d;r[k]=Array.isArray(x)?x.map((v,i)=>mix(v,y[i],u)):mix(x,y,u)}return r};
window.cuadro=async g=>{const tr=TR.find(x=>g>=x.i&&g<x.i+x.n);let A,B,o;
 if(tr){const p=(g-tr.i+.5)/tr.n;[A,o]=await S[tr.a].f(local(tr.a,g));let q=tr.q||[.5,.5,0,0];if(tr.modo===2){const h=tr.a==='A'?S.A.hueco():S.K.ojo();const r0=tr.a==='A'?.030:.012;q=[h[0],h[1],r0,Math.log(2.0/r0)]}const[B1,o2]=await S[tr.b].f(local(tr.b,g));B=B1;o={...mezO(o,o2,sm(p)),modo:tr.modo,p,sem:tr.sem||1,q}}
 else if(g>=CR.i&&g<CR.i+CR.n){if(!rtC){rtC=nuevoRT(W,H);rtD=nuevoRT(W,H)}if(!cC_){const[a]=await S.D.f(193);copiaT(a,rtC);cC_=true}const[b,o2]=await S.F.f(local('F',g));o=o2;A=cristal(rtC.texture,b,(g-CR.i+.6)/CR.n,rtD,1290-960,540-470)}
 else{const s=quien(g);[A,o]=await S[s].f(local(s,g))}
 acaba(A,B,{...o,expo:(o.expo??1)*1.07,t:g/FPS});limpia()};
const cop=pase(`varying vec2 vUv;uniform sampler2D t;void main(){gl_FragColor=texture2D(t,vUv);}`,{t:{value:null}});const copiaT=(s,d)=>{cop.u.t.value=s;cop.a(d)};
const out=document.createElement('canvas');const ox=out.getContext('2d');
window.captura=async(t,s=1,q=.95)=>{await window.cuadro(Math.round(t*FPS));out.width=W*s;out.height=H*s;ox.drawImage(ren.domElement,0,0,W*s,H*s);return out.toDataURL('image/jpeg',q).split(',')[1]};
window.listo=true;
