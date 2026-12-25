// Lo que usa escenas.js: escenas, textos, luz, cámara, transiciones y rótulo final. t = SEGUNDOS desde que empieza la frase.
import * as M from './motor.js';
import {TIEMPOS,PLANOS,W,H,FPS,C,cl,mix,lin,sm,ss,exO,rnd,ren,Plano,Linea,Escena,mira,acaba,limpia,ola,junta,apaga,cae,humo,aCamara,ajusta,proyecta} from './motor.js';
export * from './motor.js';
// las letras se cargan ANTES de crear ningún texto: si no, alguna pestaña dibuja con otra letra y el rótulo parpadea
await Promise.all(["100px 'SignPainter'","700 40px 'Bodoni 72'","italic 500 40px 'Bodoni 72'","40px 'HelveticaNeue-CondensedBlack'","800 40px Inter","300 40px 'Helvetica Neue'"].map(f=>document.fonts.load(f,'aé€')));
export const AMA='#ffa012',ROJ='#ff3b30',CRE='#f7f1e6',TIN='#17150f';
const INFO=Object.fromEntries(TIEMPOS.escenas.map(x=>[x.id,x])),ES={},ORDEN=TIEMPOS.escenas.map(x=>x.id),FIN=TIEMPOS.fin;
const AVISA=[],rebota=(k,n)=>{if(n<2)return 0;const m=2*(n-1);k=((k%m)+m)%m;return k<n?k:m-k};   // si faltan fotogramas va y vuelve: nunca una cara congelada

// --- entradas y salidas de texto. Se combinan con junta(…)
export const entradas={
 ola:(t,a,px)=>ola(t,a,{d:.36,st:.014})(px),                                                                        // sube y se enfoca: contar, confesar (serif)
 golpe:(t,a)=>i=>{const u=lin(t,a+i*.016,a+.22+i*.016);return{o:sm(u*2.4),y:(1-exO(u))*80,b:(1-u)*18,c:mix(.45,1,u)}},   // seca: sentenciar (condensada)
 pinta:(t,a)=>i=>{const u=lin(t,a+i*.02,a+.14+i*.02);return{o:sm(u),s:mix(1.06,1,exO(u)),b:(1-u)*5}},                 // letra que se pinta en la pared
 maquina:(t,a)=>(i,n)=>({o:t>a+i*.05?1:0}),
 humo:(t,a)=>humo(t,a,{d:.9,st:.03}),
};
export const tiembla=(t,k=1)=>i=>{const n=Math.floor(t*15),a=q=>(rnd(i*13.7+n*3.1+q)-.5)*2;return{x:a(1)*5*k,y:a(2)*7*k,rz:a(3)*.030*k}};
export const X=(t,f,a,d=.15)=>junta(f,apaga(t,a,d));   // la misma entrada, y se apaga en a

class Dir{
 constructor(id){this.id=id;this.info=INFO[id];this.E=new Escena();this.T=[];this.enc={};this.P={};this.z=0}
 // qué trozo del plano se ve: esquina (x,y) y ancho w en píxeles del vídeo. Con w = 1800 queda margen para mover la cámara sin que asome el borde. salto = acercamiento para tapar un corte dentro del mismo plano
 encuadre(plano,{x=60,y=30,w=1800,salto=0}={}){this.enc[plano]={x,y,w,salto};return this}
 // texto dentro de la sala. x,y = píxeles de pantalla (la y es la línea de base). lado: 'izq' | 'der' | 'cen' gira un poco hacia la persona · 'pared' = pintado en la pared
 // entra/sale en segundos; como = ola | golpe | pinta | maquina | humo. ancho = píxeles que debe ocupar (mejor que px en las condensadas). en = plano o planos donde se ve
 texto(t,{letra='serif',px=110,ancho,x=96,y=300,lado='izq',color=CRE,entra=0,sale,como,en,capa='detras',extra,...o}={}){
  const z=lado==='pared'?{z:-616,sombra:0,modo:'tinta',col:color===CRE?TIN:color}:lado==='der'?{z:-240,ry:-.06,col:color}:lado==='cen'?{z:-330,al:'cen',col:color}:{z:-240,ry:.06,col:color};
  const l=new Linea({t,f:letra,px:ancho?ajusta(t,letra,ancho,o.tr||0):px,x,y,kl:0,...z,...o});this.E[capa].add(l.g);l.g.traverse(m=>m.renderOrder=6);
  l.cfg={entra,sale,como:como||(lado==='pared'?'pinta':letra==='cond'||letra==='sans'?'golpe':'ola'),en:en?[].concat(en):null,extra};this.T.push(l);return l}
 // cualquier objeto (tarjeta, lámina…) en un punto de la pantalla y a una profundidad: −600 pegado a la pared, −230 entre la pared y la gente, +170 por delante
 pon(o,{x=W/2,y=H/2,z=-300,s=1,capa=z>0?'delante':'detras',orden}={}){if(!o.parent)this.E[capa].add(o);const k=(C-z)/C;o.position.set((x-W/2)*k,(H/2-y)*k,z);o.scale.setScalar(k*s);if(orden!==undefined)o.renderOrder=orden;return o}
 camara(c,t){mira({...c,z:(c.z||0)+this.z},t??this.t)}
 // pared y gente = intensidad (1 = la real). foco = {x,y,r (0-1 de pantalla, y desde abajo), amb = luz fuera del foco, col}. desf = desenfoque de la pared. tinte = [r,g,b]
 luz({pared=1,gente=1,foco,tinte=[1,1,1],tinteGente=[1,1,1],desf=2.2,gris=0}={}){const u=this.p.pu,f=this.p.fu;u.luz.value=pared;f.luz.value=gente;u.tinte.value.set(...tinte);f.tinte.value.set(...tinteGente);u.desf.value=desf;f.gris.value=gris;
  if(foco){u.foco.value.set(foco.x??.5,foco.y??.6,foco.r??.8,foco.k??1);u.ambiente.value=foco.amb??.12;u.ftin.value.set(...(foco.col||[1,.95,.86]))}else u.foco.value.w=0}
 // --- por dentro
 toca(k){const L=this.info.planos;let q=L[0];for(const p of L)if(k>=p.en)q=p;return[q.id,q.primero+k-q.en]}
 async cuadro(g){const k=g-this.info.f0,t=k/FPS,[id,i]=this.toca(k);if(!this.P[id]){const e=this.enc[id]||{x:60,y:30,w:1800,salto:0};this.P[id]=new Plano(id,{cx:e.x,cy:e.y,px:0,py:0,w:e.w})}
  const p=this.p=this.P[id];this.E.pared.clear();this.E.pers.clear();this.E.pared.add(p.pared);this.E.pers.add(p.pers);await p.carga(rebota(i,PLANOS[id].n));this.t=t;this.z=(this.enc[id]?.salto)||0;this.camara({z:t*24,x:18-t*6},t);this.luz({});
  for(const l of this.T){const c=l.cfg;l.g.visible=!c.en||c.en.includes(id);if(!l.g.visible)continue;let f=entradas[c.como](t,c.entra,l.px);if(c.extra){const x=c.extra(t);if(x)f=junta(f,x)}if(c.sale!==undefined)f=X(t,f,c.sale);l.anima(f)}
  const o=(await this.f?.(t,id))||{};return[this.E.render(),{vin:.6,glow:.16,...o}]}
}
// escena('A', e => { …textos y objetos… ; return (t, plano) => { …luz, cámara y movimiento de cada fotograma… } })
export function escena(id,fn){if(!INFO[id]){AVISA.push(id);return}const e=new Dir(id);e.f=fn(e);ES[id]=e}

// --- transiciones: nacen de lo que acaba de pasar y no se repiten. de → a siempre son frases seguidas
const MODO={tiras:1,hueco:2,tinta:3,fundido:4,puntos:5,tiron:6,escaner:7,linea:8,arena:9,casillas:10,luz:11,cruce:13},TR=[];
// n = fotogramas (0,35-0,6 s) · antes = cuántos cuadros antes del cambio de frase empieza · hueco: letra = () => la Linea y su número de letra por la que se entra
export function transicion(a,modo,{n=Math.round(.38*FPS),antes=Math.round(n/2),q=[.5,.5,0,0],sem=1,letra,r=.02}={}){if(!INFO[a]){AVISA.push(a);return}TR.push({a:ORDEN[ORDEN.indexOf(a)-1],b:a,i:INFO[a].f0-antes,n,modo:MODO[modo],q:modo==='tiras'?[.7,0,0,0]:modo==='tiron'?[-1,0,0,0]:modo==='linea'?[0,.44,0,0]:q,sem,letra,r})}

// --- cierre: aguanta la mirada, funde a negro, se queda en negro, y el nombre entra DE GOLPE con el pulso fuerte de la música
export const CIERRE={funde:.60,negro:.30,dura:5.2};const FN=Math.round(CIERRE.negro*FPS),GOLPE=FIN+FN,TOTAL=GOLPE+Math.round(CIERRE.dura*FPS);let ROT=null;
// nombre: 1 o 2 líneas · quien: quién es · titulo: del episodio · serie: PODCAST · EPISODIO N. fondo: id de un plano para usar su pared con un foco; sin él, negro
export function cierre({nombre=[],quien='',titulo='',serie='',fondo,ancho=900,color=CRE,acento=AMA}){const E=new Escena(),L=[],pint=fondo?{modo:'tinta',z:-616,sombra:0}:{z:-330,kl:0},col=c=>fondo&&c===CRE?TIN:c,add=(t,o,a)=>{const l=new Linea({t,x:W/2,al:'cen',...pint,...o});E.detras.add(l.g);l.g.traverse(m=>m.renderOrder=6);L.push([l,a])};
 const px=nombre.map(s=>Math.min(ajusta(s,'cond',ancho),nombre.length>1?270:360));let y=nombre.length>1?300:470;nombre.forEach((s,i)=>{if(i)y+=px[i]*(/[ÁÉÍÓÚÑÜ]/.test(s)?1.46:1.20);add(s,{f:'cond',px:px[i],y,col:col(i?acento:color)},0)});   // las tildes de las mayúsculas necesitan sitio
 if(quien)add(quien,{f:'serif',px:50,y:y+=96,col:col(color)},.62);if(titulo)add(titulo,{f:'serif',px:72,y:y+=128,col:col(color)},1.18);if(serie)add(serie,{f:'sans',px:27,y:y+=78,col:col(acento),tr:.12},1.72);ROT={E,L,fondo,P:null}}
async function rotulo(g){const t=(g-GOLPE)/FPS,R=ROT;if(!R||t<0)return[null,{expo:0}];const f=1-ss(t,CIERRE.dura-.5,CIERRE.dura-.05),z=exO(lin(t,0,.42)),sh=Math.exp(-t*9);
 if(R.fondo){R.P??=new Plano(R.fondo,{cx:0,cy:0,px:0,py:0,w:W});await R.P.carga(0);R.E.pared.clear();R.E.pared.add(R.P.pared);const u=R.P.pu;u.luz.value=1+.5*sh;u.desf.value=.5;u.foco.value.set(.5,.52,mix(.6,.98,z),1);u.ambiente.value=.03}
 mira({z:-150*(1-z)+t*15,x:sh*10*Math.sin(t*90),y:sh*8*Math.sin(t*77)},t);for(const[l,a]of R.L)l.anima(a?X(t,entradas.ola(t,a,l.px),99):()=>({o:1,s:mix(1.16,1,z)}));return[R.E.render(),{vin:.42,glow:.12,expo:f}]}

// --- línea de tiempo
const quien=g=>{let r=ORDEN[0];for(const k of ORDEN)if(g>=INFO[k].f0)r=k;return r},POR={vin:.6,glow:.16,niebla:0,flash:0,nc:[.46,.2,.24],expo:1,grano:.018,ca:.0009};
const entre=(a,b,u)=>{const r={};for(const k in POR){const x=a[k]??POR[k],y=b[k]??POR[k];r[k]=Array.isArray(x)?x.map((v,i)=>mix(v,y[i],u)):mix(x,y,u)}return r};
async function pinta(g){let A,B,o;const tr=TR.find(x=>g>=x.i&&g<x.i+x.n);
 if(g>=FIN){[A,o]=await rotulo(g);if(!A){A=(await ES[ORDEN.at(-1)].cuadro(FIN-1))[0]}}
 else if(tr&&ES[tr.a]&&ES[tr.b]){const p=(g-tr.i+.5)/tr.n;let o1,o2,q=tr.q;[A,o1]=await ES[tr.a].cuadro(g);if(tr.modo===2){const[l,i]=tr.letra(),h=proyecta(l.L[i]);q=[h[0],h[1],tr.r,Math.log(2.2/tr.r)]}[B,o2]=await ES[tr.b].cuadro(g);o={...entre(o1,o2,sm(p)),modo:tr.modo,p,sem:tr.sem,q}}
 else[A,o]=await ES[quien(g)].cuadro(g);
 let ex=o.expo??1;if(g<FIN)ex*=1-ss(g/FPS,FIN/FPS-CIERRE.funde,FIN/FPS-.02);acaba(A,B,{...POR,...o,expo:ex*1.02,t:g/FPS});limpia()}
export async function arranca(){const sob=AVISA.filter((x,i)=>AVISA.indexOf(x)===i);if(sob.length)console.log('en escenas.js hay escenas o transiciones de frases que no existen:',sob.join(' '));
 for(const k of ORDEN)if(!ES[k])escena(k,()=>()=>({}));   // las frases sin escena salen con el plano tal cual
 const out=document.createElement('canvas'),ox=out.getContext('2d');window.DUR=TOTAL;window.FPS=FPS;
 window.captura=async(g,s=1,q=.95)=>{await pinta(Math.round(g));out.width=W*s;out.height=H*s;ox.drawImage(ren.domElement,0,0,W*s,H*s);return out.toDataURL('image/jpeg',q).split(',')[1]};window.listo=true}
