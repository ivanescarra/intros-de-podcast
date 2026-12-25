// LAS ESCENAS DE ESTE EPISODIO: una por frase. Esto es lo que se diseña cada vez; el ejemplo está hecho con tres frases del podcast «Que no se me note» 1.
// Los tiempos de cada palabra salen de trabajo/palabras.txt (paso 6). Cada texto entra con la voz o hasta 0,2 s antes, y aguanta hasta que cambia la idea.
import {escena,transicion,cierre,arranca,X,tiembla,entradas,junta,cl,mix,lin,ss,exO,io,rnd,pulso,atras,AMA,ROJ,CRE,TIN} from './director.js';
import * as O from './objetos.js';

/* ── A · «Un día es madre mía, tío, qué bueno soy, y el día siguiente es que no valgo una…» · la luz dorada se apaga en frío y las estrellas se caen ── */
escena('A',e=>{e.encuadre('A1',{x:50,y:30});
 e.texto('un día es',{px:116,y:196,entra:-.1,sale:2.26});e.texto('MADRE MÍA, TÍO,',{letra:'cond',ancho:860,x:92,y:352,entra:.58,sale:2.28});e.texto('QUÉ BUENO SOY',{letra:'cond',ancho:960,x:92,y:576,color:AMA,entra:1.6,sale:2.3});
 e.texto('y el día siguiente es que',{px:92,y:206,entra:2.5,color:'#cfd3dc'});e.texto('NO VALGO',{letra:'cond',ancho:800,x:92,y:516,entra:4.26,color:'#e9ebf0'});
 const S=[0,1,2,3,4].map(()=>O.estrella(1)),V=S.map(()=>O.estrella(0));
 return t=>{const frio=ss(t,2.30,2.62),oro=ss(t,.10,1.2)*(1-frio);e.camara({z:t*20,x:22-t*6,ry:.006-t*.0015});
  e.luz({pared:mix(mix(.80,.92,oro),.50,frio),gente:mix(1.02,.90,frio),foco:{x:.74,y:.60,r:mix(.95,.52,frio),k:mix(.65,1,frio),amb:mix(.30,.07,frio),col:frio>.5?[.74,.86,1]:[1,.90,.66]},tinte:[mix(1,.8,frio),mix(mix(1,.9,oro),.92,frio),mix(mix(1,.66,oro),1.06,frio)],tinteGente:[mix(1,.84,frio),mix(1,.93,frio),mix(1,1.04,frio)]});
  S.forEach((o,i)=>{const cae=3.02+(4-i)*.24,f=Math.max(0,t-cae),u=lin(t,1.62+i*.10,1.86+i*.10);o.visible=u>0&&f<.9;e.pon(o,{x:176+i*172,y:716+1500*f*f-120*f,z:-230,s:.88*Math.max(.01,atras(u,2))});o.rotation.z=(rnd(i*5)-.5)*7*f;o.u.op.value=1-ss(f,.45,.75);
   V[i].visible=t>cae;e.pon(V[i],{x:176+i*172,y:716,z:-236,s:.88});V[i].u.op.value=ss(t,cae,cae+.12)*.9});
  return{vin:mix(.50,.82,frio)}}});

/* ── B · «¿Te ha pasado ponerte el corazón hoy en día aún? Sí, y ahora más que las primeras veces» · la sala late en rojo ── */
escena('B',e=>{e.encuadre('B1',{x:50,y:30}).encuadre('B2',{x:50,y:30,salto:46}).encuadre('B3',{x:60,y:24}).encuadre('B4',{x:30,y:16,w:1850});
 const D={lado:'der',x:930,en:['B1','B2']};e.texto('¿te ha pasado',{...D,px:112,y:196,entra:0});e.texto('ponerte',{...D,px:112,y:318,entra:.5});e.texto('EL CORAZÓN',{...D,letra:'cond',ancho:850,x:926,y:532,color:ROJ,entra:1.22});e.texto('hoy en día aún?',{...D,px:112,y:656,entra:1.76});
 e.texto('y ahora',{px:136,x:100,y:170,entra:3.62,en:'B3'});e.texto('MÁS',{letra:'cond',ancho:760,x:94,y:752,color:ROJ,entra:4.1,en:'B3'});e.texto('que las',{lado:'cen',px:112,x:960,y:246,entra:5.02,en:'B4'});e.texto('PRIMERAS VECES',{lado:'cen',letra:'cond',ancho:860,x:960,y:420,entra:5.08,en:'B4'});
 return(t,p)=>{const der=p==='B3',b=Math.exp(-Math.pow((((t*1.35)%1)-.46)/.10,2)),ro=ss(t,.9,1.5)*(.35+.65*b);e.camara({z:der?(t-3.47)*60:t*30,x:der?22:-22+t*8,ry:der?.006:-.006});
  e.luz({pared:.66*(1+.35*b),foco:{x:der?.72:p==='B4'?.5:.28,y:.58,r:.8,amb:.13+.1*b,col:[1,mix(.95,.55,ro),mix(.86,.45,ro)]},tinte:[1,mix(1,.62,ro),mix(1,.58,ro)]});return{vin:.66,glow:.2}}});

/* ── C · «…no sé cómo empezar. ¿Y qué hago?» · se queda solo en el foco y todo se apaga ── */
escena('C',e=>{e.encuadre('C1',{x:30,y:16,w:1850}).encuadre('C2',{x:40,y:14});
 e.texto('y… no sé',{lado:'cen',px:112,x:960,y:236,entra:0,en:'C1'});e.texto('CÓMO EMPEZAR',{lado:'cen',letra:'cond',ancho:860,x:960,y:430,entra:.6,como:'maquina',en:'C1'});e.texto('¿y qué hago?',{lado:'der',letra:'ital',px:176,x:916,y:470,entra:1.86,en:'C2'});
 return(t,p)=>{e.camara({z:20+t*30,y:4});e.luz({pared:.56,gente:.98,foco:{x:p==='C2'?.34:.24,y:.58,r:.5,amb:.06}});return{vin:.72}}});

transicion('B','linea');
transicion('C','cruce',{n:16});
cierre({nombre:['MIGUEL ÁNGEL','MARÍN'],quien:'monologuista',titulo:'¿Se quita el miedo a hablar en público?',serie:'QUE NO SE ME NOTE  ·  EPISODIO 1'});
arranca();
