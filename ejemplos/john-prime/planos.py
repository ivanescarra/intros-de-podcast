"""Planos de la intro de John Prime «texto dentro del plató». Fuente: tramos ya cortados del bruto sin colorear (~/…/intro-podcast-john/render/base, 1920×1080, 29,97 fps).
P = (id, archivo, inicio en el bruto, fin en el bruto, cámara). Los tiempos del bruto son los de la v5 aprobada; las pausas internas cortas se dejan naturales."""
import os
FPS=30000/1001; W,H=1920,1080; FF=os.path.expanduser("~/.local/bin/ffmpeg"); J=os.path.expanduser("~/ediciones-con-ia/videos/intro-podcast-john/")
INI={"c01_0":41.425,"c02_0":143.88,"c03_0":5334.95,"c04_0":1446.765,"c05_0":1419.0,"c06_0":1615.13,"c07_0":1693.745,"c08_0":2931.725,"c09_0":3244.96,"c10_0":3358.2,"c11_0":3993.44,"c12_0":4200.13,"c13_0":6252.335,"c13_1":6258.15,"c14_0":4025.1}
SRC=lambda c:J+f"render/base/{c}.mov"
fr=lambda c,t:round((t-INI[c])*FPS)
# id: (archivo, primer fotograma, último+1, cámara). M = medio, C = primer plano, W = general
P={"A":("c01_0",3,157,"M"),"B1":("c02_0",10,45,"M"),"B2":("c02_0",76,130,"M"),"C":("c03_0",0,70,"C"),"D1":("c04_0",38,54,"C"),"D2":("c04_0",54,232,"M"),"F":("c06_0",0,72,"M"),
"G":("c07_0",16,75,"C"),"H":("c08_0",11,93,"W"),"I":("c09_0",0,146,"C"),"J":("c10_0",0,80,"M"),"K":("c11_0",0,99,"W"),"L":("c12_0",16,146,"C"),"M1":("c13_0",0,22,"C"),"M2":("c13_0",22,100,"W"),"M3":("c13_1",0,118,"W"),"N":("c14_0",4,92,"C")}
