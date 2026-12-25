// Motor «plató»: pared real, textos, personas recortadas y primer término como planos en 3D con una sola cámara. Todo en espacio de pantalla (sin conversión de color).
// Normalmente NO se toca: las escenas se escriben en escenas.js con las piezas de director.js. Aquí están:
//   Plano   pared (al fondo, z −620) + gente recortada (z 0) de un plano, con luz, tinte, foco y desenfoque de la pared
//   Linea   texto letra a letra, en cualquier punto de la sala. modo 'tinta' = pintado en la pared (multiplica: se ve el ladrillo)
//   tarjeta un dibujo 2D como objeto 3D · lamina un plano con sombreador propio (lluvia, halos, brochazos) · Mundo objetos 3D con luces y sombras
//   Escena  junta las capas en orden: pared → detrás → gente → delante
//   mira    la cámara · acaba transición, brillo, viñeta, grano · cristal la imagen se rompe en trozos
import * as T from '../lib/three.module.js';
export {T};
export const TIEMPOS=await(await fetch('/trabajo/tiempos.json')).json(),PLANOS=await(await fetch('/trabajo/planos.json')).json();
export const W=1920,H=1080,FPS=TIEMPOS.fps,C=2015;
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), mix=(a,b,u)=>a+(b-a)*u, lin=(t,a,b)=>cl((t-a)/(b-a)), sm=u=>{u=cl(u);return u*u*(3-2*u)}, ss=(t,a,b)=>sm(lin(t,a,b)),
 exO=u=>{u=cl(u);return u>=1?1:1-Math.pow(2,-10*u)}, cuO=u=>1-Math.pow(1-cl(u),3), cuI=u=>Math.pow(cl(u),3), io=u=>{u=cl(u);return u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2}, atras=(u,s=1.4)=>{u=cl(u)-1;return 1+(s+1)*u*u*u+s*u*u},
 rnd=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)}, pulso=(t,t0,a,b)=>t<t0?0:t<t0+a?sm((t-t0)/a):Math.exp(-(t-t0-a)/b);
export const ren=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});
ren.setPixelRatio(1);ren.setSize(W,H);ren.autoClear=false;ren.outputColorSpace=T.LinearSRGBColorSpace;ren.toneMapping=T.NoToneMapping;document.body.appendChild(ren.domElement);
const RT=(w,h,m=false,d=false)=>new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,minFilter:m?T.LinearMipmapLinearFilter:T.LinearFilter,magFilter:T.LinearFilter,generateMipmaps:m,depthBuffer:d,samples:0});
export const cam=new T.PerspectiveCamera(2*Math.atan(H/2/C)*180/Math.PI,W/H,10,9000);
const VS=`varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`;
export const RUIDO=`float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+17.7;a*=.5;}return s;}`;
const GRADO=`vec3 grado(vec3 c){c=clamp(c,0.,1.);c=mix(c,c*c*(3.-2.*c),.32);float l=dot(c,vec3(.3,.59,.11));return max(l+(c-l)*1.10,0.);}`;
// --- pantalla completa
const fsCam=new T.OrthographicCamera(-1,1,1,-1,0,1), fsG=new T.PlaneGeometry(2,2);
export function pase(frag,u){const m=new T.ShaderMaterial({uniforms:u,vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:frag,depthTest:false,depthWrite:false});const s=new T.Scene();const q=new T.Mesh(fsG,m);q.frustumCulled=false;s.add(q);return{u,m,a(rt){ren.setRenderTarget(rt);ren.render(s,fsCam)}}}
const copia=pase(`varying vec2 vUv;uniform sampler2D t;void main(){gl_FragColor=texture2D(t,vUv);}`,{t:{value:null}});
const gau=pase(`varying vec2 vUv;uniform sampler2D t;uniform vec2 d;void main(){vec4 s=vec4(0.);float w=0.;for(int i=-8;i<=8;i++){float g=exp(-float(i*i)/28.);s+=texture2D(t,vUv+d*float(i))*g;w+=g;}gl_FragColor=s/w;}`,{t:{value:null},d:{value:new T.Vector2}});
const rtQ=RT(W/4,H/4),rtE=RT(W/8,H/8);
function desenfoca(src,dst,w,h,r){const tmp=w===W/4?rtQ:rtE;copia.u.t.value=src;copia.a(dst);for(const k of[1,r]){gau.u.t.value=dst.texture;gau.u.d.value.set(k/w,0);gau.a(tmp);gau.u.t.value=tmp.texture;gau.u.d.value.set(0,k/h);gau.a(dst)}}
// --- texturas de vídeo
const cache=new Map();
export async function img(u,mip=false){if(cache.has(u))return cache.get(u);const re=await fetch(u);if(!re.ok)throw new Error('falta '+u+' (¿has pasado p5_mascaras.py a ese plano?)');const b=await re.blob();const im=await createImageBitmap(b,{imageOrientation:'flipY',premultiplyAlpha:'none',colorSpaceConversion:'none'});const t=new T.Texture(im);t.flipY=false;t.colorSpace=T.NoColorSpace;t.generateMipmaps=mip;t.minFilter=mip?T.LinearMipmapLinearFilter:T.LinearFilter;t.needsUpdate=true;cache.set(u,t);return t}
export function limpia(){for(const[k,t]of cache)if(/\/[fa]_\d+/.test(k)&&cache.size>14){t.image.close?.();t.dispose();cache.delete(k)}}
// --- plano: pared + personas de un plano del episodio, encuadrados con (cx,cy) → (px,py) y ancho de recorte w
export class Plano{
 constructor(id,{cx,cy,px,py,w,zp=-620}){this.id=id;this.s=W/w;this.zp=zp;this.k=(C-zp)/C;const x0=cx-px*w,y0=cy-py*w*9/16;this.off=[(W/2-(x0+w/2))*this.s,-(H/2-(y0+w*9/32))*this.s];
  const g=new T.PlaneGeometry(W*this.s,H*this.s);
  this.pu={t:{value:null},luz:{value:1},tinte:{value:new T.Vector3(1,1,1)},desf:{value:2.2},foco:{value:new T.Vector4(.5,.5,.5,0)},ambiente:{value:.05},m:{value:1.7},rel:{value:1},ftin:{value:new T.Vector3(1,1,1)},sat:{value:.92},cu:{value:new T.Vector4(9,9,0,0)}};
  this.pared=new T.Mesh(new T.PlaneGeometry(W*this.s*this.k*1.7,H*this.s*this.k*1.7),new T.ShaderMaterial({uniforms:this.pu,depthTest:false,depthWrite:false,vertexShader:`varying vec2 vUv;varying vec4 vP;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);vP=gl_Position;}`,
   fragmentShader:`varying vec2 vUv;varying vec4 vP;uniform sampler2D t;uniform float luz,desf,ambiente,m,rel;uniform vec3 tinte,ftin;uniform vec4 foco,cu;uniform float sat;${GRADO}
   void main(){vec2 u=clamp((vUv-.5)*m+.5,.001,.999);vec3 c=vec3(0.);float w=0.;for(int i=0;i<12;i++){float a=float(i)*2.39996,r=sqrt(float(i)+.5)/3.46*desf;c+=textureLod(t,clamp(u+vec2(cos(a),sin(a))*r/vec2(1920.,1080.),.001,.999),max(0.,log2(desf)-1.)).rgb;w++;}c=c/w;c=pow(c,vec3(rel));float lz=dot(c,vec3(.3,.59,.11));c=mix(vec3(lz),c,sat);vec2 z=abs(u-cu.xy)-cu.zw;c*=mix(1.,.30,1.-smoothstep(-.004,.012,max(z.x,z.y)));
   vec2 s=vP.xy/vP.w*.5+.5;float d=length((s-foco.xy)*vec2(1.7778,1.));float g=smoothstep(foco.z,foco.z*.62,d)*(.72+.42*smoothstep(foco.z*.9,0.,d));vec3 f=mix(vec3(1.),vec3(ambiente)+ftin*g*1.05,foco.w);
   gl_FragColor=vec4(c*luz*tinte*f,1.);}`}));
  this.pared.position.set(this.off[0]*this.k,this.off[1]*this.k,zp);this.pared.frustumCulled=false;
  // f = primer término YA multiplicado (imagen graduada menos la parte de pared); a.r = mate, a.g = pelo y metal con reflejo azul. desp = cuánto azul se quita cuando la pared cambia de color
  this.fu={f:{value:null},a:{value:null},bg:{value:null},luz:{value:1},rim:{value:0},desp:{value:0},gris:{value:0},gl:{value:0},gt:{value:0},tinte:{value:new T.Vector3(1,1,1)}};
  this.pers=new T.Mesh(g,new T.ShaderMaterial({uniforms:this.fu,transparent:true,depthTest:false,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
   fragmentShader:`varying vec2 vUv;uniform sampler2D f,a;uniform float luz,desp,gris,gl,gt;uniform vec3 tinte;${RUIDO}
   void main(){vec2 uv=vUv;if(gl>0.){float bn=floor(vUv.y*26.+7.*h21(vec2(gt,2.)));float d=(h21(vec2(bn,gt))-.5);uv.x+=gl*d*step(.35,h21(vec2(bn,gt+5.)));}vec4 t=texture2D(a,uv);float al=t.r;vec3 q=texture2D(f,uv).rgb;if(al<.004&&max(q.r,max(q.g,q.b))<.004)discard;
   float mx=max(max(q.r,q.g),.004),v=clamp((q.b/mx-1.08)/.5,0.,1.)*t.g*desp;q=mix(q,vec3(dot(q,vec3(.34,.56,.10)))*vec3(1.02,1.,1.05),v);q=mix(q,vec3(dot(q,vec3(.32,.57,.11)))*vec3(.97,1.,1.05),gris);gl_FragColor=vec4(q*luz*tinte,al);}`}));
  this.pers.position.set(this.off[0],this.off[1],0);this.pers.frustumCulled=false}
 async carga(k){this.pu.t.value=await img(`/trabajo/capas/${this.id}/pared.jpg`,true);const n=String(k).padStart(4,'0');[this.fu.f.value,this.fu.a.value]=await Promise.all([img(`/trabajo/capas/${this.id}/f_${n}.jpg`),img(`/trabajo/capas/${this.id}/a_${n}.jpg`)])}}
// --- letras
export const LETRA={mano:{f:"100px 'SignPainter'",tr:0},serif:{f:"700 100px 'Bodoni 72',Didot,serif",tr:-.012},cond:{f:"100px 'HelveticaNeue-CondensedBlack',Anton,Impact",tr:-.012,sy:1.5},sans:{f:"800 100px Inter",tr:-.045},fina:{f:"300 100px 'Helvetica Neue'",tr:-.02},ital:{f:"italic 500 100px 'Bodoni 72',Didot,serif",tr:0}};
const mc=document.createElement('canvas').getContext('2d');
const geoU=new T.PlaneGeometry(1,1);
const FL=`varying vec2 vUv;varying vec4 vP;uniform sampler2D map,tw;uniform vec4 r;uniform vec2 tam;uniform float blur,op,brillo,kl,dis,sem,md;uniform vec3 col;uniform vec4 corte;${RUIDO}
void main(){vec2 u=vUv;float a=0.;vec2 uv=r.xy+u*r.zw;
 if(dis>0.){vec2 q=(vP.xy/vP.w)*vec2(3.2,1.8)+sem;vec2 w=vec2(fbm(q*1.6),fbm(q*1.6+9.))-.5;uv+=w*dis*.9*r.zw*vec2(1.,.8);}
 float b=blur+dis*26.;if(b<.6)a=texture2D(map,uv).r;else{float l=max(0.,log2(b/3.));for(int i=0;i<26;i++){float an=float(i)*2.39996,ra=sqrt(float(i)+.5)/5.1*b;vec2 p=uv+vec2(cos(an),sin(an))*ra/tam;vec2 g=step(r.xy,p)*step(p,r.xy+r.zw);a+=textureLod(map,p,l).r*g.x*g.y;}a/=26.;}
 if(dis>0.){vec2 q=(vP.xy/vP.w)*vec2(5.,2.8)+sem*2.;a*=smoothstep(dis*1.15-.25,dis*1.15+.1,fbm(q));}
 if(corte.w>.5){float k=dot(vUv-.5,corte.xy)-corte.z;a*=step(0.,k*(corte.w-1.5));}
 vec2 s=vP.xy/vP.w*.5+.5;float l=dot(texture2D(tw,s).rgb,vec3(.35,.4,.55));float k=kl>1.5?smoothstep(.015,.13,l)*1.15:mix(1.,clamp(.30+l*2.6,0.,1.2),kl);
 if(kl>1.5)a*=smoothstep(.01,.09,l);a*=op;if(a<.002)discard;if(md>1.5){gl_FragColor=vec4(col*brillo*a,1.);return;}if(md>.5){float gr=.90+.10*vn(s*vec2(900.,506.));gl_FragColor=vec4(mix(vec3(1.),col,a*gr),1.);return;}vec3 cc=col*brillo*k;float mx=max(cc.r,max(cc.g,cc.b));if(mx>1.)cc=mix(cc/mx,vec3(1.),min(.55,(mx-1.)*.55));gl_FragColor=vec4(cc*a,a);}`;
export const rtW=RT(W/2,H/2,true);
function matL(tex,tam,col,kl){return new T.ShaderMaterial({uniforms:{map:{value:tex},tw:{value:rtW.texture},r:{value:new T.Vector4},tam:{value:tam},blur:{value:0},op:{value:1},brillo:{value:1},kl:{value:kl},dis:{value:0},sem:{value:0},md:{value:0},col:{value:col},corte:{value:new T.Vector4}},vertexShader:`varying vec2 vUv;varying vec4 vP;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);vP=gl_Position;}`,fragmentShader:FL,transparent:true,depthTest:false,depthWrite:false,side:T.DoubleSide,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor})}
export const hex=c=>{const x=new T.Color();x.setStyle(c,T.LinearSRGBColorSpace);return new T.Vector3(x.r,x.g,x.b)};
export const CREMA='#f6efe4',ROJO='#ff2d3f',TINTA='#0b0912',AMBAR='#ffb35c';
export class Linea{ // x,y en px de pantalla (0,0 arriba izquierda) vistos desde la cámara en reposo; px = cuerpo aparente
 constructor(o){Object.assign(this,{f:'serif',px:90,x:960,y:540,z:-300,al:'izq',col:CREMA,kl:.18,sombra:.55,ry:0,rx:0,rz:0,tr:0,chars:''},o);const L=LETRA[this.f];this.sy=o.sy??L.sy??1;const de=o.desde||{x:0,y:0,z:0};this.k=(C-(de.z||0)-this.z)/C;
  this.g=new T.Group();this.g.position.set((de.x||0)+(this.x-W/2)*this.k,(de.y||0)+(H/2-this.y)*this.k,this.z);this.g.rotation.set(this.rx,this.ry,this.rz);this.g.scale.setScalar(this.k);
  // atlas por carácter
  const R=Math.min(3,Math.max(1,1.35*Math.min(1.6,300/this.px))),P=this.px*R;this.R=R;mc.font=L.f;const cs=[...new Set(this.t+this.chars)].filter(c=>c!==' ');const pad=P*.42,hc=P*1.32+2*pad;this.cel={};let x=0,y=0,mw=4096;
  for(const c of cs){const w=mc.measureText(c).width/100*P+2*pad;if(x+w>mw){x=0;y+=hc}this.cel[c]={x,y,w,h:hc};x+=w}const cv=document.createElement('canvas');cv.width=y>0?mw:Math.ceil(x);cv.height=Math.ceil(y+hc);const g=cv.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,cv.width,cv.height);g.fillStyle='#fff';g.font=L.f.replace('100px',P+'px');g.textBaseline='alphabetic';for(const c of cs){const q=this.cel[c];g.fillText(c,q.x+pad,q.y+pad+P*.98)}
  this.tex=new T.CanvasTexture(cv);this.tex.colorSpace=T.NoColorSpace;this.tex.minFilter=T.LinearMipmapLinearFilter;this.tex.generateMipmaps=true;this.tam=new T.Vector2(cv.width,cv.height);this.pad=pad;this.P=P;this.L=[];this.S=[];this.gS=new T.Group();this.g.add(this.gS);this.pon(this.t)}
 pon(t){this.t=t;const L=LETRA[this.f];mc.font=L.f;const tr=(L.tr+this.tr)*this.px,p=this.px/100,cs=[...t];const xs=cs.map((_,i)=>mc.measureText(cs.slice(0,i).join('')+cs[i]).width*p-mc.measureText(cs[i]).width*p+tr*i);this.ancho=mc.measureText(t).width*p+tr*(cs.length-1);const x0=this.al==='izq'?0:this.al==='cen'?-this.ancho/2:-this.ancho;let j=0;
  cs.forEach((c,i)=>{if(c===' ')return;const q=this.cel[c];if(!this.L[j]){const m=new T.Mesh(geoU,matL(this.tex,this.tam,hex(this.col),this.kl));m.frustumCulled=false;this.g.add(m);this.L[j]=m;if(this.sombra){const s=new T.Mesh(geoU,matL(this.tex,this.tam,new T.Vector3(0,0,0),0));s.frustumCulled=false;this.gS.add(s);this.S[j]=s}}
   const m=this.L[j],w=q.w/this.R,h=q.h/this.R;m.visible=true;m.userData={i:j,x:x0+xs[i]+(q.w/2-this.pad)/this.R,y:(.98+.42-1.32/2-.42)*this.px*0+(this.pad+this.P*.98-q.h/2)/this.R*this.sy,w,h,c,sem:i};const r=[q.x/this.tam.x,1-(q.y+q.h)/this.tam.y,q.w/this.tam.x,q.h/this.tam.y];m.material.uniforms.r.value.set(...r);m.material.uniforms.sem.value=i*3.7;if(this.S[j])this.S[j].material.uniforms.r.value.set(...r);j++});
  if(this.modo){const M=this.modo==='tinta';for(const m of this.L){m.material.uniforms.md.value=M?1:2;m.material.blendSrc=M?T.ZeroFactor:T.DstColorFactor;m.material.blendDst=M?T.SrcColorFactor:T.OneFactor}}this.n=j;for(let i=j;i<this.L.length;i++){this.L[i].visible=false;if(this.S[i])this.S[i].visible=false}return this}
 // fn(i,n,letra) → {x,y,z,rx,ry,rz,s,o,b,c,d} · unidades en px aparentes
 anima(fn){for(let i=0;i<this.n;i++){const m=this.L[i],q=m.userData,e=fn(i,this.n,q)||{o:0},s=e.s??1,o=e.o??1;m.visible=o>.003;const sh=this.S[i];if(sh)sh.visible=m.visible&&this.sombra>0;if(!m.visible)continue;m.position.set(q.x+(e.x||0),q.y-(e.y||0),e.z||0);m.rotation.set(e.rx||0,e.ry||0,e.rz||0);m.scale.set(q.w*s*(e.sx??1),q.h*s*this.sy*(e.syy??1),1);const u=m.material.uniforms;u.blur.value=(e.b||0)*this.R;u.op.value=o;u.brillo.value=e.c??1;u.dis.value=e.d||0;if(e.col)u.col.value=e.col;if(e.corte)u.corte.value.set(...e.corte);else u.corte.value.w=0;
   if(sh){const k=this.px/90;sh.position.set(m.position.x+7*Math.min(k,2.2),m.position.y-11*Math.min(k,2.2),m.position.z-6);sh.rotation.copy(m.rotation);sh.scale.copy(m.scale);const v=sh.material.uniforms;v.blur.value=u.blur.value+Math.min(16,8+this.px*.03)*this.R;v.op.value=o*this.sombra*(1-(e.d||0));v.dis.value=0;v.corte.value.copy(u.corte.value)}}return this}
 oculta(){this.g.visible=false}}
// entradas y salidas de letras
export const ola=(t,t0,{st=.026,d=.55,dy=.46,b=13,c0=.35}={})=>px=>i=>{const u=(t-t0-i*st)/d;if(u<=0)return{o:0};const e=exO(u);return{y:(1-e)*dy*px,b:(1-e)*b,o:sm(u*2.6),c:mix(c0,1,sm((u-.08)/.55))}};
export const junta=(...fs)=>(i,n,q)=>{const r={};for(const f of fs){const e=f(i,n,q);if(!e)continue;for(const k in e)r[k]=(k==='o'||k==='c'||k==='s'||k==='sx'||k==='syy')?(r[k]??1)*e[k]:(k==='col'||k==='corte')?e[k]:(r[k]??0)+e[k]}return r};
export const apaga=(t,t0,d=.3,st=0)=>i=>{const u=sm((t-t0-i*st)/d);return{o:1-u,c:1-.5*u}};
export const aCamara=(t,t0,{d=.55,z=900,st=.02,x=0,y=0,b=26}={})=>(i,n)=>{const u=cl((t-t0-i*st)/d),e=u*u*(1.6*u-.6+.0)*1;const k=Math.max(0,u*u);return{z:k*z,x:k*x*(i-n/2)/n*2,y:k*y,b:k*b,o:1-sm((u-.55)/.45)}};
export const cae=(t,t0,{d=1.0,st=.0,px=100}={})=>i=>{const u=Math.max(0,t-t0-rnd(i+3)*.16-i*st);if(!u)return{};const v=u/d;return{y:(620*u*u-70*u)*px/90,x:(rnd(i*7)-.5)*190*u*px/90,z:420*v*v,rz:(rnd(i*5)-.5)*4.2*v,rx:(rnd(i*3)-.5)*3*v,ry:(rnd(i*9)-.5)*3*v,b:22*v,o:1-sm((v-.55)/.45)}};
export const humo=(t,t0,{d=.95,st=.03}={})=>i=>{const u=cl((t-t0-i*st)/d);if(u<=0)return{o:0};return{d:1-sm(u),o:sm(u*2.2)}};
// --- tarjeta: lienzo 2D como plano 3D (paneles, billetes, carteles); desenfoque propio
export function tarjeta(cv,w,h,{seg=1,kl=0}={}){const t=new T.CanvasTexture(cv);t.colorSpace=T.NoColorSpace;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.anisotropy=8;const m=new T.Mesh(new T.PlaneGeometry(w,h,seg,seg),new T.ShaderMaterial({uniforms:{t:{value:t},tw:{value:rtW.texture},tam:{value:new T.Vector2(cv.width,cv.height)},blur:{value:0},op:{value:1},luz:{value:1},kl:{value:kl},col:{value:new T.Vector3(1,1,1)}},transparent:true,depthTest:false,depthWrite:false,side:T.DoubleSide,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,vertexShader:`varying vec2 vUv;varying vec4 vP;varying vec3 vN;void main(){vUv=uv;vN=normalize(normalMatrix*normal);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);vP=gl_Position;}`,
 fragmentShader:`varying vec2 vUv;varying vec4 vP;varying vec3 vN;uniform sampler2D t,tw;uniform vec2 tam;uniform float blur,op,luz,kl;uniform vec3 col;void main(){vec4 c=vec4(0.);if(blur<.6)c=texture2D(t,vUv);else{float l=max(0.,log2(blur/3.2));for(int i=0;i<32;i++){float a=float(i)*2.39996,r=sqrt(float(i)+.5)/5.66*blur;vec2 p=vUv+vec2(cos(a),sin(a))*r/tam;vec2 g=step(vec2(0.),p)*step(p,vec2(1.));vec4 q=textureLod(t,p,l);c+=q*g.x*g.y;}c/=32.;}
 float n=.55+.45*abs(vN.z);vec2 s=vP.xy/vP.w*.5+.5;float li=dot(texture2D(tw,s).rgb,vec3(.35,.4,.55));float k=mix(1.,clamp(.3+li*2.6,0.,1.2),kl);gl_FragColor=vec4(c.rgb*col*luz*n*k,c.a)*op;}`}));t.premultiplyAlpha=true;m.frustumCulled=false;m.u=m.material.uniforms;m.tex=t;return m}
export const lienzo=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');f?.(g,w,h);c.g=g;return c};
// --- escena del plató
export class Escena{constructor(){this.pared=new T.Scene();this.detras=new T.Scene();this.pers=new T.Scene();this.delante=new T.Scene();this.rtB=RT(W,H);this.rtF=RT(W,H);this.rtb=RT(W/4,H/4)}
 render(){ren.setClearColor(0x000000,1);ren.setRenderTarget(rtW);ren.clear();ren.render(this.pared,cam);ren.setRenderTarget(this.rtB);ren.clear();ren.render(this.pared,cam);ren.render(this.detras,cam);this.tras?.(this.rtB);desenfoca(this.rtB.texture,this.rtb,W/4,H/4,2.2);
  copia.u.t.value=this.rtB.texture;copia.a(this.rtF);this.pers.traverse(o=>{if(o.material?.uniforms?.bg)o.material.uniforms.bg.value=this.rtb.texture});ren.setRenderTarget(this.rtF);ren.render(this.pers,cam);ren.render(this.delante,cam);this.ante?.(this.rtF);return this.rtF.texture}}
export function mira({x=0,y=0,z=0,rx=0,ry=0,rz=0}={},t=0){const a=.8;cam.position.set(x+a*(5*Math.sin(t*.9)+3*Math.sin(t*1.7+1)),y+a*(4*Math.sin(t*.7+2)+2*Math.sin(t*1.9)),C-z);cam.rotation.set(rx+.0006*Math.sin(t*.8),ry+.0007*Math.sin(t*.6+1),rz+.0008*Math.sin(t*.5));cam.updateMatrixWorld()}
// --- acabado: transición entre dos imágenes, niebla, brillo, viñeta, grano
const rtP=RT(W,H),rtG=RT(W/8,H/8),rtG2=RT(W/4,H/4);
const tras=pase(`varying vec2 vUv;uniform sampler2D a,b;uniform float p,modo,sem;uniform vec4 q;${RUIDO}
vec3 tira(sampler2D t,vec2 u,float d,float s){vec3 c=vec3(0.);float j=h21(u*vec2(1920.,1080.)+sem);for(int i=0;i<26;i++)c+=texture2D(t,vec2(clamp(u.x+d+s*(float(i)+j)/26.,.002,.998),u.y)).rgb;return c/26.;}
void main(){vec2 u=vUv;vec3 c;
 if(modo<.5)c=texture2D(a,u).rgb;
 else if(modo<1.5){ // tiras: cada fila se estira como un rastro de luz y deja ver el plano nuevo
  float f=floor(u.y*150.),g=floor(u.y*34.),r=h21(vec2(f,sem)),r2=h21(vec2(g,sem+3.));float k=mix(r,r2,.55);float e=smoothstep(0.,1.,p);float on=smoothstep(k*.42+.22,k*.42+.40,e);float am=sin(3.14159*e);
  vec3 A=tira(a,u,-am*.22*(k*.8+.2)*q.x,-am*.34*k*q.x),B=tira(b,u,(1.-e)*.30*(k*.7+.3)*q.x,(1.-e)*.36*k*q.x);c=mix(A,B,on);float l=dot(c,vec3(.33));c=mix(c,vec3(l)*1.05,am*.45);}
 else if(modo<2.5){ // entrar por el hueco de una letra
  vec2 d=(u-q.xy)*vec2(1.7778,1.);float R=q.z*exp(p*q.w);float e=length(d*vec2(1.55,1.)/R);float m=1.-smoothstep(.97,1.02+.02/R,e);c=mix(texture2D(a,u).rgb,texture2D(b,u).rgb,m);}
 else if(modo<3.5){ // tinta que quema y abre
  float n=fbm(u*vec2(5.2,2.9)+sem)*.62+fbm(u*vec2(17.,9.6)+sem)*.20+length((u-q.xy)*vec2(1.5,1.))*.42;float h=mix(.16,1.32,p);float m=smoothstep(h,h-.045,n),o=smoothstep(h+.16,h+.0,n);c=mix(texture2D(a,u).rgb*(1.-o*.98),texture2D(b,u).rgb*(1.-.9*smoothstep(h-.12,h-.02,n)),m);}
 else if(modo>12.5){ // una silueta cruza por delante de la cámara y detrás ya está el plano nuevo
  float x=mix(-.95,1.95,p),cab=1.-smoothstep(.62,.80,length((u-vec2(x,.62))*vec2(1.7778,1.)*vec2(1.,.86))/.62);float an=mix(.62,.30,smoothstep(.10,.55,u.y));float cu=(1.-smoothstep(an-.10,an+.06,abs(u.x-x)))*(1.-smoothstep(.42,.66,u.y));float m=clamp(max(cab,cu),0.,1.);float filo=smoothstep(.02,.5,m)*(1.-smoothstep(.5,.98,m));vec3 F=mix(texture2D(a,u).rgb,texture2D(b,u).rgb,smoothstep(x+.05,x-.05,u.x));c=mix(F,vec3(.020,.018,.024)+vec3(1.,.86,.62)*filo*.05,m);}
 else if(modo<4.5){float e=smoothstep(0.,1.,p);c=mix(texture2D(a,u).rgb,texture2D(b,u).rgb,e);}
 else if(modo<5.5){ // puntos que crecen y dejan ver el plano nuevo
  vec2 g=vec2(48.,27.),k=(floor(u*g)+.5)/g;float d=length((u-k)*g),z=length((k-q.xy)*vec2(1.7778,1.));float r=clamp(p*2.3-z*.72-.05,0.,1.)*.80;c=mix(texture2D(a,u).rgb,texture2D(b,u).rgb,smoothstep(r+.035,r-.035,d));}
 else if(modo<6.5){ // tirón: el plano viejo sale entero y el nuevo entra detrás, con rastro
  float e=p<.5?4.*p*p*p:1.-pow(-2.*p+2.,3.)/2.;float v=12.*pow(1.-abs(2.*p-1.),2.)*.018;c=vec3(0.);float j=h21(u*vec2(1920.,1080.));for(int i=0;i<16;i++){vec2 w=u-q.xy*(e+v*((float(i)+j)/16.-.5));vec2 s=step(vec2(0.),w)*step(w,vec2(1.));c+=s.x*s.y>.5?texture2D(a,w).rgb:texture2D(b,clamp(w+q.xy,.001,.999)).rgb;}c/=16.;}
 else if(modo<7.5){ // barrido de escáner
  vec2 g=vec2(64.,36.),k=floor(u*g);float x=p*1.5-.22,h=h21(k+sem),d=x-u.x;float on=step(h*.20,d);vec3 A=texture2D(a,u).rgb,B=texture2D(b,mix((k+.5)/g,u,smoothstep(.20,.34,d))).rgb;c=mix(A,B,on);float f=exp(-abs(d-h*.20)*34.);c+=vec3(.25,.85,1.)*f*.75;}
 else if(modo<8.5){ // línea plana: cruza la pantalla, se enciende y el plano nuevo se abre desde ella
  float L=smoothstep(0.,.34,p),h=pow(smoothstep(.26,1.,p),2.2)*1.02,d=abs(u.y-q.y);vec3 A=texture2D(a,u).rgb*mix(1.,.45,L),B=texture2D(b,u).rgb;c=mix(A,B,smoothstep(h+.004,h-.004,d)*step(.26,p));float x=step(u.x,L*1.05);c+=vec3(1.,.96,.90)*(exp(-abs(d-h)*260.)*1.1+exp(-abs(d-h)*34.)*.38)*x*(1.-smoothstep(.80,1.,p));}
 else if(modo<9.5){ // arena: el plano viejo cae en granos
  float n=(1.-u.y)*.62+vn(vec2(u.x*9.+sem,2.))*.22+h21(floor(u*vec2(640.,360.)))*.16;float h=p*1.18-.05;float m=smoothstep(h-.015,h+.015,n);float ce=smoothstep(h+.24,h,n);float ca=h21(vec2(floor(u.x*640.),sem));vec3 A=texture2D(a,clamp(u+vec2(0.,ce*ce*.16*(.4+ca)),0.,1.)).rgb;A=mix(A,vec3(.95,.74,.36)*(.35+.8*h21(floor(u*vec2(640.,360.))+floor(p*20.))),ce*.72);c=mix(texture2D(b,u).rgb,A,m);}
 else if(modo<10.5){ // casillas que se giran
  vec2 g=vec2(20.,11.25),k=floor(u*g),f=fract(u*g);float d=(k.x/g.x*.62+(1.-k.y/g.y)*.38)*.62;float z=clamp((p-d)/.38,0.,1.);z=z*z*(3.-2.*z);float s=abs(cos(3.14159*z));float w=(f.x-.5)/max(s,.02)+.5;vec2 v=(k+vec2(w,f.y))/g;float in_=step(0.,w)*step(w,1.);vec3 A=texture2D(a,v).rgb,B=texture2D(b,v).rgb;c=mix(texture2D(b,u).rgb*.30,(z<.5?A:B)*(.45+.55*s),in_);}
 else { // barrido de luz dorada
  float s=u.x+(1.-u.y)*.30,e=p*1.62-.16;c=mix(texture2D(b,u).rgb,texture2D(a,u).rgb,smoothstep(e-.012,e+.012,s));c+=vec3(1.,.70,.24)*(exp(-abs(s-e)*13.)*1.15+exp(-abs(s-e)*70.)*.8);}
 gl_FragColor=vec4(c,1.);}`,{a:{value:null},b:{value:null},p:{value:0},modo:{value:0},sem:{value:1},q:{value:new T.Vector4(1,0,0,0)}});
const luces=pase(`varying vec2 vUv;uniform sampler2D t;void main(){vec3 c=texture2D(t,vUv).rgb;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(.80,1.12,l),1.);}`,{t:{value:null}});
const fin=pase(`varying vec2 vUv;uniform sampler2D t,g,g2;uniform float vin,grano,t0,glow,niebla,flash,expo,ca;uniform vec3 nc;${RUIDO}
void main(){vec2 u=vUv,d=u-.5;vec3 c=vec3(texture2D(t,u+d*ca).r,texture2D(t,u).g,texture2D(t,u-d*ca).b);c+=texture2D(g,u).rgb*glow+texture2D(g2,u).rgb*glow*.5;
 if(niebla>0.){float n=fbm(u*vec2(2.6,1.5)+vec2(t0*.16,-t0*.05))*.7+fbm(u*vec2(6.,3.4)-vec2(t0*.22,t0*.08))*.3;float k=niebla*smoothstep(.22,.8,n);c=c*(1.-k*.35)+nc*k;}
 float v=dot(d*vec2(1.12,1.),d*vec2(1.12,1.));c*=1.-vin*.78*smoothstep(.12,.60,v);c*=expo;c=c+flash*(vec3(1.,.985,.96)-c*.4);c=c/(1.+max(c-.86,0.)*.75);
 float n=h21(u*vec2(1920.,1080.)+fract(t0*13.7)*91.)+h21(u*vec2(1920.,1080.)*1.01+fract(t0*7.3)*53.)-1.;float l=dot(c,vec3(.3,.6,.1));c+=n*grano*(.55+.8*sqrt(max(l,0.))*(1.-l));gl_FragColor=vec4(c,1.);}`,{t:{value:null},g:{value:null},g2:{value:null},vin:{value:.8},grano:{value:.022},t0:{value:0},glow:{value:.35},niebla:{value:0},flash:{value:0},expo:{value:1},ca:{value:.0009},nc:{value:new T.Vector3(.5,.35,.4)}});
export function acaba(A,B,o={}){const x={modo:0,p:0,sem:1,q:[1,0,0,0],vin:.8,glow:.35,niebla:0,nc:[.5,.35,.4],flash:0,expo:1,grano:.022,ca:.0009,t:0,...o};tras.u.a.value=A;tras.u.b.value=B||A;tras.u.p.value=x.p;tras.u.modo.value=x.modo;tras.u.sem.value=x.sem;tras.u.q.value.set(...x.q);tras.a(rtP);
 luces.u.t.value=rtP.texture;luces.a(rtG2);desenfoca(rtG2.texture,rtG,W/8,H/8,2.6);{gau.u.t.value=rtG2.texture;gau.u.d.value.set(1.2/(W/4),0);gau.a(rtQ);gau.u.t.value=rtQ.texture;gau.u.d.value.set(0,1.2/(H/4));gau.a(rtG2)}
 const u=fin.u;u.t.value=rtP.texture;u.g.value=rtG.texture;u.g2.value=rtG2.texture;for(const k of['vin','glow','niebla','flash','expo','grano','ca'])u[k].value=x[k];u.nc.value.set(...x.nc);u.t0.value=x.t;fin.a(null)}

export const ajusta=(t,f,ancho,tr=0)=>{mc.font=LETRA[f].f;return ancho/(mc.measureText(t).width/100+(LETRA[f].tr+tr)*([...t].length-1))};
export function proyecta(o){const v=new T.Vector3();o.getWorldPosition(v);v.project(cam);return[v.x*.5+.5,v.y*.5+.5]}
export const tono=pase(`varying vec2 vUv;uniform sampler2D t;uniform float e;void main(){vec3 x=texture2D(t,vUv).rgb*e;x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);gl_FragColor=vec4(pow(clamp(x,0.,1.),vec3(.4545)),1.);}`,{t:{value:null},e:{value:1}});
export const nuevoRT=RT;

// --- mundo 3D con luces, visto por la misma cámara del plató (unidades en px, z=0 es el plano de las personas)
const pega=new T.ShaderMaterial({uniforms:{t:{value:null},e:{value:1},op:{value:1}},transparent:true,depthTest:false,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}`,
 fragmentShader:`varying vec2 vUv;uniform sampler2D t;uniform float e,op;void main(){vec4 k=texture2D(t,vUv);if(k.a<.002)discard;vec3 x=max(k.rgb/k.a,0.)*e;x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=pow(clamp(x,0.,1.),vec3(.4545));gl_FragColor=vec4(x*k.a,k.a)*op;}`});
const pegaS=new T.Scene();{const q=new T.Mesh(fsG,pega);q.frustumCulled=false;pegaS.add(q)}
let rt3=null,rt3b=null;
export class Mundo{constructor(){this.s=new T.Scene();this.e=1;this.op=1;this.blur=0}
 pinta(dst){if(!rt3){rt3=RT(W,H,false,true);rt3.samples=4;rt3b=RT(W/2,H/2)}ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;ren.setRenderTarget(rt3);ren.setClearColor(0,0);ren.clear();ren.render(this.s,cam);ren.setClearColor(0,1);let src=rt3.texture;
  pega.uniforms.t.value=src;pega.uniforms.e.value=this.e;pega.uniforms.op.value=this.op;ren.setRenderTarget(dst);ren.render(pegaS,fsCam)}}
// plano con sombreador propio dentro de la sala: el fragmento recibe vUv y vP y devuelve color premultiplicado
export function lamina(frag,u,w,h){const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.ShaderMaterial({uniforms:u,vertexShader:`varying vec2 vUv;varying vec4 vP;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);vP=gl_Position;}`,fragmentShader:`varying vec2 vUv;varying vec4 vP;${RUIDO}
${frag}`,transparent:true,depthTest:false,depthWrite:false,side:T.DoubleSide,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor}));m.frustumCulled=false;m.u=m.material.uniforms;return m}

// --- cristal: la imagen A se rompe desde un punto y los trozos caen por delante de B
let vid=null;
export function cristal(A,B,p,dst,ix=0,iy=0){if(!vid){vid={s:new T.Scene(),L:[]};const N=15,R=[0,170,380,660,1040,1700],pt=(r,k)=>{if(!r)return[0,0];const a=(k%N)/N*6.2832+(rnd(k%N+r*9)-.5)*.30,d=R[r]*(1+(rnd((k%N)*3+r*17)-.5)*.34*(r<5?1:0));return[Math.cos(a)*d,Math.sin(a)*d]};
  const mt=()=>new T.ShaderMaterial({uniforms:{t:{value:null},br:{value:0},op:{value:1}},vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec2 vUv;uniform sampler2D t;uniform float br,op;void main(){gl_FragColor=vec4(texture2D(t,clamp(vUv,.001,.999)).rgb*(1.+br)+max(br,0.)*.10,op);}`,side:T.DoubleSide,transparent:true,depthTest:false,depthWrite:false});
  for(let r=0;r<5;r++)for(let k=0;k<N;k++){const q=r?[[pt(r,k),pt(r+1,k),pt(r+1,k+1)],[pt(r,k),pt(r+1,k+1),pt(r,k+1)]]:[[pt(0,0),pt(1,k),pt(1,k+1)]];for(const tr of q){const cx=(tr[0][0]+tr[1][0]+tr[2][0])/3,cy=(tr[0][1]+tr[1][1]+tr[2][1])/3,g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(tr.flatMap(v=>[v[0]-cx,v[1]-cy,0]),3));g.setAttribute('uv',new T.Float32BufferAttribute(tr.flatMap(v=>[(v[0]+ix)/W+.5,(v[1]+iy)/H+.5]),2));const m=new T.Mesh(g,mt());m.frustumCulled=false;m.userData={cx,cy,r,n:vid.L.length};vid.s.add(m);vid.L.push(m)}}
  vid.c=new T.PerspectiveCamera(2*Math.atan(H/2/C)*180/Math.PI,W/H,10,9000);vid.c.position.z=C}
 copia.u.t.value=B;copia.a(dst);const t=p;for(const m of vid.L){const q=m.userData,n=q.n,d=rnd(n*3)*.10+q.r*.035,u=Math.max(0,t-d)/(1-d*.6),v=u*u;m.material.uniforms.t.value=A;m.position.set(ix+q.cx*(1+.35*u+.25*v),iy+q.cy*(1+.25*u)-(1500*v+80*u)*(.75+rnd(n)*.7),(160+900*rnd(n*7))*v);m.rotation.set((rnd(n*5)-.5)*5*u,(rnd(n*11)-.5)*5*u,(rnd(n*13)-.5)*3*u);m.material.uniforms.br.value=u>0?.35*Math.sin(n*1.7+u*7)*Math.min(1,u*6):0;m.material.uniforms.op.value=1-sm((u-.72)/.28)}
 ren.setRenderTarget(dst);ren.render(vid.s,vid.c);return dst.texture}
