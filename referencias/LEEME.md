# Las intros de referencia

**Míralas antes de escribir una línea.** Vídeos enteros: https://drive.google.com/drive/folders/1hq7ySrxXasS8SA0wx1cSNEZgBL_nOoal

Aquí hay una hoja por intro, un fotograma por segundo, con su tiempo. Sirven para seguir el desglose; el movimiento, la luz y el sonido solo se entienden en el vídeo.

## Cómo analizarlas

1. Descarga la carpeta entera (400 MB): `uvx gdown --folder https://drive.google.com/drive/folders/1hq7ySrxXasS8SA0wx1cSNEZgBL_nOoal -O referencias/videos`. Si falla, pídele a la persona que la baje a mano.
2. Saca fotogramas a 6 por segundo de los trozos que te interesen: `ffmpeg -ss 20 -t 5 -i intro.mp4 -vf "fps=6,scale=640:-2,tile=6x5" -frames:v 1 hoja.jpg`
3. En cada frase apunta: qué palabra manda, con qué letra, dónde está respecto a la persona, qué hace la luz, qué objeto hay, cómo se pasa a la siguiente.
4. Mide el ritmo: cada cuánto aparece algo nuevo (0,3-0,8 s) y cuánto aguanta cada texto.
5. Escribe en tres frases qué tienen en común. Si tu resumen vale para cualquier vídeo con subtítulos grandes, vuelve a mirar.

## 1 · «Que no se me note» 1 — Dani Escarrà con Miguel Ángel Marín · 57,7 s

`hojas/dani-escarra.jpg` · La más reciente. **Todavía sin el visto bueno de Iván.** La idea: su pared blanca es un club de comedia.

| Segundo | Frase | Qué pasa en la sala |
| --- | --- | --- |
| 0 | No es miedo escénico, es que estás nervioso. ¿O también tuviste miedo escénico cuando te sacaste el carnet? | Pintado en la pared y tachado de un brochazo; «nervioso» tiembla; cae el carnet con la L |
| 6,1 | ¿Te ha pasado ponerte el corazón hoy en día aún? — Sí, y ahora más que las primeras veces | El latido recorre la pared y la sala se enciende en rojo con cada golpe |
| 12,1 | Cuando tú miras el público… | Apagón, foco y cabezas del público en primer término; lluvia, relámpago y grietas |
| 19,6 | Un día es madre mía, qué bueno soy, y el día siguiente… | Cinco estrellas que se caen; de dorado a frío |
| 25,1 | ¿Te imaginas, Nuri, que me ganara la vida como monologuista? | Neón que se enciende letra a letra; «juntos» se parte y se vuelve a unir |
| 34,7 | La risa es como la fiebre, es un síntoma | Termómetro de «ja» a «JAJAJA» |
| 41,7 | Como estés pendiente de ti, ya no eres tú | Marco de cámara que te sigue; se queda en blanco y negro |
| 44,7 | …no sé cómo empezar. ¿Y qué hago? | Micro solo bajo el foco, texto que se escribe y se para, apagón |
| 52,0 | Rótulo | El nombre pintado en su pared, bajo un foco que oscila |

## 2 · Antonio Moar · 53,8 s

`hojas/antonio-moar.jpg` · v2, con las máscaras rehechas. Contador con 3.600 puntos que se encienden; MANIPULAR colgando de hilos; el pulso que se queda plano en el 30 y llega a la lápida del 75; reloj de arena; cien casillas; la sala se vuelve dorada con «vale oro»; tres impactos en GUARDAESPALDAS; la palabra tiembla con las turbulencias.

## 3 · John Prime · 56 s

`hojas/john-prime.jpg` · v2. **De esta dijeron «las animaciones me encantan».** Fíjate en el cierre: es la corrección ya aplicada.

## 4 · Podcast #3, Antonio y Javier · 45 s

`hojas/podcast-3-antonio-y-javier.jpg` · v2. La primera del estilo: «en general está bastante bien». Entrada por la O de LOCURA, puertas en 3D con SE ALQUILA, sala que late en rojo.

## 5 · Estilo anterior (HyperFrames)

John Prime v5, **aprobada**. Sirve para ver de dónde venimos y para episodios donde no se pueda hacer el plató.

## Qué se copia y qué no

**Se copia:** texto dentro de la sala, luz que obedece a la frase, letra según el tono, un objeto por idea, transiciones que nacen de lo anterior, cierre con golpe.
**No se copia:** los objetos concretos, las frases, los colores de cada sala ni los rótulos. Cada intro sale de su episodio y de su pared.
