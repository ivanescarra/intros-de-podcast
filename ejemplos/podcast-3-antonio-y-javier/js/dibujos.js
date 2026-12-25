// Dibujos en lienzo 2D: ficha del piso, billete, persona, marco de cámara, llave, casa a línea
import {lienzo} from './motor.js';
const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r)};
export const corazon=(g,x,y,s)=>{g.beginPath();g.moveTo(x,y+s*.32);g.bezierCurveTo(x,y,x-s*.5,y-.02*s,x-s*.5,y+s*.30);g.bezierCurveTo(x-s*.5,y+s*.60,x-s*.14,y+s*.78,x,y+s*.98);g.bezierCurveTo(x+s*.14,y+s*.78,x+s*.5,y+s*.60,x+s*.5,y+s*.30);g.bezierCurveTo(x+s*.5,y-.02*s,x,y,x,y+s*.32);g.closePath()};
export function ficha(){const W=1640,H=1160;return lienzo(W,H,g=>{ // ficha de un piso: casa al anochecer con las luces encendidas
 rr(g,0,0,W,H,46);g.fillStyle='#f4eee4';g.fill();g.save();rr(g,34,34,W-68,850,30);g.clip();
 let q=g.createLinearGradient(0,34,0,884);q.addColorStop(0,'#141031');q.addColorStop(.42,'#3a2563');q.addColorStop(.72,'#b4577a');q.addColorStop(.92,'#ffb27a');g.fillStyle=q;g.fillRect(0,0,W,900);
 for(let i=0;i<70;i++){const x=(i*733%1600)+20,y=(i*397%360)+44;g.fillStyle=`rgba(255,245,230,${.15+(i%5)*.12})`;g.fillRect(x,y,3,3)}
 g.fillStyle='#2a1a44';g.beginPath();g.moveTo(0,700);g.bezierCurveTo(300,610,520,690,800,640);g.bezierCurveTo(1100,590,1300,680,1640,610);g.lineTo(1640,900);g.lineTo(0,900);g.fill();
 const ab=(x,y,s)=>{const q=g.createLinearGradient(x-50*s,0,x+50*s,0);q.addColorStop(0,'#140d24');q.addColorStop(.7,'#241636');q.addColorStop(1,'#4a2747');g.fillStyle=q;g.beginPath();g.moveTo(x,y-330*s);g.bezierCurveTo(x+34*s,y-240*s,x+58*s,y-90*s,x+40*s,y+30*s);g.lineTo(x-40*s,y+30*s);g.bezierCurveTo(x-58*s,y-90*s,x-34*s,y-240*s,x,y-330*s);g.fill();g.fillRect(x-5*s,y+20*s,10*s,60*s)};ab(120,770,1.25);ab(222,780,.95);ab(300,785,.70);ab(1470,775,1.15);ab(1560,770,1.45);
 g.fillStyle='#120d20';g.fillRect(0,800,W,100);
 // volúmenes
 const v=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h)};v(360,470,560,340,'#e9e0d3');v(360,470,560,16,'#c9bba9');v(760,330,520,480,'#f6efe6');v(735,312,570,24,'#2b2036');v(335,452,430,24,'#2b2036');v(1180,520,220,290,'#c4a988');for(let i=0;i<11;i++)v(1180+i*20,520,3,290,'#9c8062');
 const lz=(x,y,w,h)=>{const l=g.createLinearGradient(x,y,x,y+h);l.addColorStop(0,'#ffe2a6');l.addColorStop(1,'#ffab4f');g.fillStyle=l;g.shadowColor='#ffb35c';g.shadowBlur=60;g.fillRect(x,y,w,h);g.shadowBlur=0;g.fillStyle='#2b2036';for(let i=0;i<=Math.round(w/95);i++)g.fillRect(x+i*w/Math.round(w/95)-3,y,6,h);g.fillRect(x,y-3,w,6);g.fillRect(x,y+h-3,w,6)};
 lz(410,560,290,250);lz(810,390,410,150);lz(810,620,310,190);g.fillStyle='rgba(60,34,30,.75)';g.beginPath();g.ellipse(520,745,30,54,0,0,7);g.fill();g.fillRect(900,740,120,12);g.fillRect(912,752,8,58);g.fillRect(1000,752,8,58);
 // piscina
 const p=g.createLinearGradient(0,820,0,884);p.addColorStop(0,'#58c7e0');p.addColorStop(1,'#2a6fb0');g.fillStyle=p;g.beginPath();g.moveTo(420,826);g.lineTo(1120,826);g.lineTo(1210,884);g.lineTo(330,884);g.fill();g.fillStyle='rgba(255,190,110,.55)';g.fillRect(440,836,220,7);g.fillRect(820,846,260,7);g.restore();
 })}
export function corazonC(lleno){return lienzo(360,360,g=>{g.fillStyle='#f4eee4';g.beginPath();g.arc(180,180,150,0,7);g.fill();corazon(g,180,92,190);if(lleno){g.fillStyle='#ff2d3f';g.fill()}else{g.strokeStyle='#17121f';g.lineWidth=16;g.stroke()}})}
export function billete(){return lienzo(1500,920,(g,W0,H0)=>{ // billete inventado, no copia ninguno real
 const W=1200,H=620;g.translate(150,150);
 rr(g,0,0,W,H,18);const q=g.createLinearGradient(0,0,W,H);q.addColorStop(0,'#7fb58a');q.addColorStop(.5,'#cfe6c4');q.addColorStop(1,'#4f8f68');g.fillStyle=q;g.fill();g.strokeStyle='rgba(20,70,44,.6)';g.lineWidth=6;rr(g,28,28,W-56,H-56,12);g.stroke();for(let i=0;i<26;i++){g.beginPath();g.lineWidth=2.4;g.strokeStyle='rgba(24,84,52,.30)';g.arc(W*.62,H*.5,40+i*13,0,7);g.stroke()}
 g.fillStyle='rgba(16,64,40,.9)';g.font="900 230px Inter";g.fillText('100',70,H-90);g.font="900 120px Inter";g.fillText('€',W-170,150);g.fillStyle='rgba(24,80,50,.5)';g.beginPath();g.moveTo(520,470);for(let i=0;i<5;i++){g.rect(540+i*70,250,34,220)}g.rect(510,214,400,36);g.rect(510,470,400,30);g.fill()})}
export function persona(){return lienzo(200,300,g=>{g.fillStyle='#fff';g.beginPath();g.arc(100,74,46,0,7);g.fill();g.beginPath();g.roundRect(28,140,144,150,[62,62,16,16]);g.fill()})}
export function llave(){return lienzo(900,900,g=>{g.translate(450,450);g.rotate(-.7);g.fillStyle='#ffd9a0';g.beginPath();g.arc(-210,0,170,0,7);g.arc(-210,0,82,0,7,true);g.fill();g.fillRect(-60,-38,450,76);g.fillRect(250,30,54,96);g.fillRect(338,30,54,76)})}
export function visor(){return lienzo(1920,1080,g=>{g.strokeStyle='#fff';g.lineWidth=7;const L=(x,y,a,b)=>{g.beginPath();g.moveTo(x+a*110,y);g.lineTo(x,y);g.lineTo(x,y+b*110);g.stroke()};L(150,120,1,1);L(1770,120,-1,1);L(150,960,1,-1);L(1770,960,-1,-1);g.lineWidth=4;g.beginPath();g.moveTo(930,540);g.lineTo(990,540);g.moveTo(960,510);g.lineTo(960,570);g.stroke()})}
