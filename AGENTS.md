# Intros de podcast · «Texto dentro del plató»

Este repositorio te enseña a hacer intros de podcast como las de `referencias/`. Lo escribió otro Claude después de hacer varias, con las correcciones que le hicieron. Tú tienes el código, el porqué de cada cosa y los fallos ya cometidos.

**Empieza por la skill `.claude/skills/intro-podcast/SKILL.md`.** Son los pasos, en orden, con la orden exacta y la guía de cada uno.

| Carpeta | Qué hay |
| --- | --- |
| `guia/` | 01 frases · 02 voz · **03 máscaras** · 04 escenas · 05 sonido · 06 revisión · **07 errores** · 08 HyperFrames · **09 Mac Intel** |
| `plantilla/` | El código. No se trabaja aquí: `./nueva.sh nombre episodio.mp4` hace una copia en `intros/` |
| `ejemplos/` | El código real de cada intro, para leer y copiar trozos |
| `referencias/` | Las intros terminadas, con su desglose y el enlace a los vídeos |
| `PREFERENCIAS.md` | Lo que va diciendo la persona. Se crea con la primera intro y manda sobre las guías |

## Cómo hablar con la persona

- En su idioma y sin tecnicismos: «el recorte de la persona», no «el matte».
- Una pregunta cada vez, y solo si de verdad depende de ella: las frases, la música, el título y los nombres del rótulo.
- Al entregar: qué es, cuánto dura, qué has dibujado que no es real, si la música puede dar una reclamación en YouTube y qué no has podido comprobar.

## Cuidado con

- **Qué Mac es**: `uname -m`. Si dice `x86_64`, lee `guia/09-mac-intel.md` antes de instalar.
- La memoria: el número de procesos se elige solo (3 con 16 GB). No lo subas.
- El disco: 10-15 GB por intro. `trabajo/` se puede borrar al acabar; se rehace con los pasos 3-5.
- No subas a ningún sitio el episodio, los vídeos ni `intros/`: están fuera de git a propósito.
