---
name: intro-podcast
description: Hace la intro de un episodio de podcast con el estilo «Texto dentro del plató» - las frases del propio episodio aparecen en la pared real, detrás de la gente y del micro, y la luz de la sala cambia con lo que se dice. Úsala cuando pidan la intro de un podcast o de una entrevista, «una intro como las de referencia», texto detrás de la persona, máscaras o recortes de personas en vídeo, o corregir una intro hecha con esta plantilla. No es para reels verticales ni para subtítulos.
---

# Intro de podcast · «Texto dentro del plató»

45-60 s: 8-14 frases del propio episodio, una escena por frase, y un cierre con el nombre del invitado. Trabajas en una copia de `plantilla/` dentro de `intros/<nombre>/`. Todas las órdenes se lanzan desde esa carpeta.

## Antes de nada

1. Lee `PREFERENCIAS.md` si existe: manda sobre todo lo demás.
2. Si es tu primera intro, **mira las referencias** (`referencias/LEEME.md`) y lee `guia/03-mascaras.md` y `guia/07-errores.md` enteras. Son las que evitan repetir el trabajo.
3. `uname -m`: si dice `x86_64`, es un Mac Intel. Lee `guia/09-mac-intel.md`: cambian los tiempos y hay que declarar a mano el micro y el portátil.
4. Comprueba que el episodio sirve. **Cámara fija**, **pared con aire** a un lado de quien habla y **el archivo entero**. Si falla algo, dilo y propón el estilo anterior (`guia/08-hyperframes.md`, C). Vale el vídeo ya publicado, a 1080p.

## Pasos

| # | Orden | Qué haces tú | Guía |
| --- | --- | --- | --- |
| 0 | `./instalar.sh` (una vez) y `./nueva.sh nombre /ruta/episodio.mp4` (desde la raíz) | Pon `FPS` en `episodio.py`: el que imprime | — |
| 1 | `.venv/bin/python p1_transcribir.py` | Lees `trabajo/transcripcion.txt` **entera** y propones la tabla de frases. **PARA y espera el OK** | 01 |
| 2 | `… p2_voz.py bordes` → `… p2_voz.py limpiar` → `… p2_voz.py` | Ajustas `FRASES` hasta que cada corte caiga en silencio. 0,7 s de hueco tras la última | 02 |
| 3 | `… p3_fotogramas.py` | Miras `trabajo/hojas/planos.jpg` y rellenas `CAMARA` y `CAMARAS` (pared, muebles, **micro a mano**) | 03 |
| 4 | `… p4_pared.py` | Miras `trabajo/hojas/paredes.jpg` | 03 |
| 5 | `… p5_mascaras.py prueba A1:40 B1:20` + `… revisar/ver_mate.py` → `… p5_mascaras.py` | Primero dos fotogramas, luego todo. Después `… revisar/consistencia.py` **< 2,6** | 03 |
| 6 | `… p6_palabras.py` | Tabla de escenas (idea, objeto, luz, letra, salida) y `motor/js/escenas.js` | 04 |
| 7 | `node motor/render.mjs fotos "A:0.5,A:2"` … hasta que cada escena esté bien | Miras cada hoja en grande | 04 |
| 8 | `node motor/render.mjs video trabajo/mudo.mp4` → `… p7_mezcla.py trabajo/mudo.mp4 v1.mp4` | Rellenas `sonido.py` | 05 |
| 9 | `… revisar/final.py v1.mp4` y `… revisar/tira.py` | La lista **entera** de la guía | 06 |

Tiempos en un Mac M4 con 16 GB, medidos (en un Intel, calcula entre dos y cuatro veces más): fotogramas de tres frases, 30 s; paredes, 15 s por plano; máscaras, entre 0,5 y 1,6 s por fotograma; render, 1 min por cada 600 fotogramas. Lanza en segundo plano lo que pase de dos minutos y no lances dos pasos pesados a la vez.

## Lo que no se negocia

- **Nada se monta sin la tabla de frases aprobada.**
- **Las máscaras se miden y se miran ampliadas al 200 %**, no en hojas pequeñas. Nunca el recorte automático tal cual.
- **Nunca se cambia el fondo de la persona**, ni se le añade luz de contorno.
- **Ninguna cara congelada.** Ningún texto encima de una cara.
- **Empieza hablando el invitado.** Sin rótulo de apertura.
- **A oscuras solo si la frase lo pide**, y viéndose quien habla.
- **Ningún sonido con tono.** Música a nivel fijo, sin huecos. −14 LUFS.
- **El cierre se nota**: fundido 0,6 s, negro 0,3 s, nombre de golpe, 5 s.
- **Cada intro es de su episodio**: objetos nuevos, idea nueva. El ejemplo de `escenas.js` se borra entero.
- **Solo la marca de ese podcast.** Si no la tienes, pregunta.
- Di siempre qué no has podido comprobar. No oyes: el sonido está medido, no escuchado.

## Cuando te corrijan

Apunta la frase literal y la fecha en `PREFERENCIAS.md`, arregla eso en **toda** la intro, no solo en ese segundo, y no toques lo que ya gustaba. Versión nueva con número nuevo; la anterior se queda hasta que digan cuál vale.
