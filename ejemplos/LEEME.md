# Ejemplos: el código real de cada intro

Son los proyectos tal como quedaron, para **leer y copiar trozos**, no para ejecutar: les faltan los vídeos, las rutas son de otro ordenador y muchas medidas son de esa sala. Para una intro nueva, parte siempre de `plantilla/`.

El código va muy apretado. No pasa nada: busca por el nombre de la escena o por el comentario.

| Carpeta | Sala | Qué mirar |
| --- | --- | --- |
| `dani-escarra/` | Pared de ladrillo **blanco**, desde el vídeo ya publicado, 30 fps | `js/main.js`: las 8 escenas del club de comedia. `mate.py`: la receta original de pared clara. `perilla.py`, `mueble.py`, `tela.py`, `limpia.py`, `estab.py`, `costura.py`: arreglos para casos concretos. `ladrillo.py`: coser una pared entera para el rótulo. `avance.py`: usar el avance del episodio como fuente de imagen |
| `antonio-moar/` | Pared **azul** lisa, brazo de micro grande, 24 fps | `mate.py`: el croma con mechones sueltos, metal con reflejo y una sola máscara para lo quieto. `bordes.py`: medir cortes. `js/cosas.js`: marioneta, chat, reloj de arena, lápida, currículum, avión, barra de pesas |
| `john-prime/` | Pared morada, plano general con dos micros | `micros.py`: **cómo se dibuja un brazo de micro a mano**, trozo a trozo. `js/laminas.js`, `js/tiendas.js` |
| `podcast-3-antonio-y-javier/` | Tres personas en el mismo plano | `objetos.py`: una máscara fija por objeto. `js/puertas.js`: un mundo 3D aparte |
| `hyperframes-octubre/` | — | El estilo anterior, en HyperFrames. Ver `guia/08-hyperframes.md` |

En `js/motor.js` de cada uno está el motor de ese momento. El de `plantilla/motor/js/motor.js` es el más reciente.
