"""LO ÚNICO QUE CAMBIA DE UN EPISODIO A OTRO. Todo lo demás de la plantilla lee de aquí.
Rellénalo por fases: primero EPISODIO y FPS → p1; luego FRASES (con el OK de la persona) → p2 y p3; luego CAMARA y CAMARAS → p4 y p5."""

EPISODIO = "fuente/episodio.mp4"      # el episodio ENTERO, no solo los trozos: la pared vacía sale de todo el vídeo
FPS = "30"                            # los fps reales del archivo: "24", "25", "30", "30000/1001"… Nunca convertir (da tirones)
IDIOMA = "es"
W, H = 1920, 1080                     # tamaño de trabajo. Todas las coordenadas de este archivo van en estos píxeles

# Frases aprobadas, en orden. Cada una: (letra, [(desde, hasta, hueco), …]) en segundos del episodio.
# Varios trozos en una frase = se han quitado pausas o muletillas de en medio. «hueco» = silencio que se deja detrás, en segundos
# (0,05-0,25 entre trozos y frases; 0,7 en la última, para que quepa el fundido a negro).
FRASES = [
    ("A", [(911.50, 914.10, 0.70)]),
]

# Voz ya limpia (Adobe Podcast o similar). None = se usa la del episodio. Ver guia/02-voz.md
VOZ_LIMPIA = None                     # "fuente/voz_limpia.wav"  (la que devolvió Adobe para trabajo/voz_para_limpiar.wav)

# Qué cámara es cada plano. p3 crea los planos solo y enseña una hoja (trabajo/hojas/planos.jpg); aquí les pones nombre.
CAMARA = {}                           # {"A1": "general", "A2": "primer_plano"}

# Cómo es cada cámara. Lo que no pongas usa el valor por defecto. Polígonos: [(x,y), (x,y), …]
#   pared     "clara" (blanca, crema, gris claro) o "color" (azul, roja, verde, madera oscura: cualquier tono distinto de la piel)
#   no_pared  muebles y cuadros que están DETRÁS de la gente (estantería, escudo, martillo). Sin declararlos, el recorte los coge a ratos y parpadean.
#             Lo que está delante (portátil, micro) no va aquí: va en «fijos»
#   fijos     cosas quietas que van DELANTE del texto: brazo del micro, pie, monitor. Un polígono por pieza → una sola máscara para todo el plano
#   opaco     zonas que siempre son primer término (la mesa, de su borde hacia abajo)
#   veto      rectángulos (x0,y0,x1,y1) con rótulos quemados en el vídeo publicado
CAMARAS = {
    "general": dict(pared="clara", no_pared=[], fijos=[], opaco=[], veto=[]),
}
