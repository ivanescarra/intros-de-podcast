"""Planos de la intro del episodio 1 de «Que no se me note» (Dani Escarrà con Miguel Ángel Marín). Fuente: el vídeo publicado, 1080p a 30 fps.
P: id → (primer fotograma del episodio, último+1, cámara). A = general (y sus recortes), B = primer plano de Miguel Ángel, S = pantalla partida (izquierda A, derecha B)."""
import os
FPS=30; W,H=1920,1080; FF=os.path.expanduser("~/.local/bin/ffmpeg"); D=os.path.dirname(os.path.abspath(__file__)); SRC=D+"/fuente/ep1.mp4"
P={"A1":(54,94,"B"),"A2":(94,132,"A"),"A3":(132,235,"A"),
"B1":(45478,45611,"A"),"B2":(45611,45663,"A"),"B3":(45663,45702,"A"),
"H1":(37878,37985,"A"),"H2":(37985,38128,"S"),"D":(27312,27483,"A"),
"C1":(24916,25082,"A"),"C2":(25190,25262,"A"),"F1":(20256,20404,"A"),"F2":(20641,20806,"B"),
"E1":(84552,84597,"A"),"E2":(84888,84988,"A"),"E3":(84988,85073,"A"),
"I1":(101204,101230,"A"),"I2":(101230,101304,"A"),
"J1":(92518,92616,"A"),"J2":(92616,92668,"A"),"J3":(92774,92847,"A"),"J4":(92847,92886,"A")}
