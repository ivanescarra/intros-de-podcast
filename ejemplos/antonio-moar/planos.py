"""Planos de la intro de Antonio Moar «texto dentro del plató». Fuente: tramos ya cortados en la intro aprobada (~/…/intro-podcast-moar/render/base4, 1920×1080, 24 fps)."""
import os
FPS=24; W,H=1920,1080; FF=os.path.expanduser("~/.local/bin/ffmpeg"); J=os.path.expanduser("~/ediciones-con-ia/videos/intro-podcast-moar/")
CL="c01_0 c02_0 c03_0 c03_1 c04_0 c05_0 c06_0 c06_1 c07_0 c08_0 c08_1 c08_2 c09_0 c09_1 c10_0 c11_0 c12_0 c12_1 c13_0 c14_0 c15_0".split()
SRC=lambda c:J+f"render/base4/{c}.mov"
# id: (tramo, primer fotograma, último+1, cámara). C = primer plano, M = medio con mesa, W = general. La cámara no se movió en todo el episodio: una pared y unos objetos fijos por cámara.
P={"A":("c01_0",11,70,"C"),"B":("c02_0",0,75,"M"),"C1":("c03_0",0,52,"M"),"C2":("c03_1",0,32,"M"),"D":("c04_0",0,71,"M"),"E":("c05_0",0,80,"W"),"F1":("c06_0",4,10,"C"),"F2":("c06_1",0,108,"C"),"G":("c07_0",4,48,"C"),
"H1":("c08_0",0,26,"W"),"H2":("c08_1",0,11,"C"),"H3":("c08_2",0,47,"C"),"I1":("c09_0",0,39,"M"),"I2":("c09_1",0,36,"M"),"J":("c10_0",0,91,"M"),"K1":("c11_0",8,50,"M"),"K2":("c11_0",50,93,"W"),"L2":("c12_1",0,76,"M"),"M":("c13_0",0,81,"M"),"N":("c14_0",0,35,"C"),"O":("c15_0",0,66,"C")}
