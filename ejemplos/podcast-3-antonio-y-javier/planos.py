"""Planos de la intro «texto dentro del plató»: (id, inicio en el bruto, fotogramas, cámara, margen antes). El tramo de voz validado empieza «margen» fotogramas después del inicio."""
import os
FPS=24; SRC=os.path.expanduser("~/Downloads/02 Últimos 7 días/Vídeos/#07 - CALVO-002 H265.mp4"); FF=os.path.expanduser("~/.local/bin/ffmpeg")
f=1/24
P=[("A1",53.75,80,"G1",0),("A2",53.75+80*f,54,"G2",0),("B",33.36,102,"W",0),("C",1529.62-6*f,122,"WC",6),("D1",281.25-6*f,62,"I",6),
("E",218.77-10*f,145,"G1",10),("F1",460.08,36,"WF",0),("F2",461.98-2*f,68,"G2",2),("Ga",1092.02,68,"G1",0),("Gb",1095.08,24,"G1",0),("Gc",1095.08+1,42,"G2",0),
("Ha",1264.78-10*f,29,"G1",10),("Hb",1264.78+19*f,32,"G2",0),("I",1559.68,48,"G1",0),("J",6.08-8*f,175,"I",8)]
