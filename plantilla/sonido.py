"""EL SONIDO DE ESTE EPISODIO. Lo lee p7_mezcla.py."""
MUSICA = None              # "fuente/musica.mp3"  (la elige la persona; mira los derechos si va a YouTube)
PULSO = 60.0               # segundo de la PISTA en que rompe (el golpe fuerte, mejor justo después de un bajón). Se hace coincidir con el nombre del rótulo final
MUSICA_DB = -17            # nivel de la música respecto a la voz. Fijo de principio a fin: nunca sube ni baja con la voz
# (frase, segundo dentro de la frase, sonido, dB respecto a la voz). Sonidos: "golpe" (grave de cine), "toque" (seco y corto), "aire" (whoosh, solo si algo SE MUEVE). O la ruta de un archivo
# El pico del sonido cae en ese instante. Pocos y sutiles: si uno llama la atención, sobra volumen
EVENTOS = [
    ("A", 2.36, "golpe", -11), ("A", 0.02, "aire", -17), ("B", 1.24, "toque", -14), ("B", 4.18, "toque", -14), ("C", 0.0, "aire", -17), ("C", 1.9, "toque", -15),
]
