# 03 · Las máscaras

La máscara es el recorte que separa a la persona del fondo para poder meter texto detrás. **Es lo que más se nota y lo que más veces nos han devuelto.** Lee esto entero antes de tocar `p5_mascaras.py`.

![Pelo y micro: arriba el recorte automático, abajo el método de esta guía](../referencias/mascaras-antes-y-despues.jpg)

Arriba, la v1 que nos devolvieron: pelo a tijera, picos con pared pegada, un cable de color raro. Abajo, el mismo fotograma con este método.

## La idea

El recorte automático (Apple Vision, RMBG, SAM, `remove-background`…) **no basta nunca** como resultado final:

- corta el pelo «a tijera»: una línea limpia donde debería haber mechones;
- cambia un poco en cada fotograma, y eso en vídeo **tiembla**;
- pierde y recupera piezas finas: el brazo del micro, el cable, una perilla blanca.

Lo que hacemos es **un croma sin croma**. Como la cámara está fija, podemos saber cómo es la pared vacía (paso 4). Entonces, punto por punto: lo que es igual que la pared, es pared; lo que no, es persona; y lo intermedio (un mechón, un borde borroso) es una mezcla que se puede calcular. Vision solo dice **dónde** buscar.

## Paso a paso

### 1. La pared vacía (`p4_pared.py`)

En una hora de episodio la gente se mueve, así que casi todos los trozos de pared se ven en algún momento.

1. Se sacan 400 fotogramas: el 60 % repartido por todo el episodio y el 40 % cerca de cada frase, con la misma luz.
2. En cada uno se tapa a las personas **y lo que sostienen**, dilatando 41 px. Si te quedas corto, en la pared aparece un humo con forma de manos.
3. Se alinea cada fotograma con el plano (SIFT). Así sirven los del plano general para los cerrados, y desaparecen solos los rótulos quemados.
4. Punto por punto, el valor de en medio de las veces que se vio.

**Mira `trabajo/hojas/paredes.jpg` antes de seguir.** Los borrones donde está siempre el cuerpo dan igual: nunca se ven. Lo que no puede haber es manchas, restos de pelo o humo alrededor de la silueta. Si los hay: sube `CLAVES=800`, o añade la zona a `no_pared`.

### 2. Describir cada cámara (`episodio.py`)

| Campo | Cuándo | Cómo |
| --- | --- | --- |
| `pared` | Siempre | `"clara"` si es blanca, crema o gris claro. `"color"` si tiene tono propio |
| `no_pared` | Muebles y cuadros **de detrás**: estantería, sofá, un objeto decorativo | Un polígono por mueble, sin apurar. **No te lo saltes**: en una prueba, el recorte cogió un martillo de adorno al pasar la mano cerca y el plano temblaba un 7,6 %; declarándolo bajó al 5,2 %, y lo que queda es una mano que se mueve rápido |
| `fijos` | Brazo del micro, pie, cable, monitor: cosas **quietas** que tapan el texto | Un polígono **por pieza**, ceñido, leído sobre un fotograma a tamaño real |
| `opaco` | La mesa de su borde hacia abajo | Un polígono |
| `veto` | Rótulos quemados en el vídeo publicado | Rectángulos |

**Los `fijos` son la mitad del truco.** Que el micro también tape el texto es lo que más ayuda a creérselo, y con una sola máscara para todo el plano **no puede temblar**. Dibújalos con calma: `revisar/cuadricula.py A1:30 1400:700:520:380` amplía ese trozo con los píxeles numerados. Saca 15-30 puntos por pieza. Mira `ejemplos/john-prime/micros.py`: los siete trozos de un brazo de micro.

### 3. Dos fotogramas de prueba, no todo

```bash
.venv/bin/python p5_mascaras.py prueba A1:60 B2:45
```
```bash
.venv/bin/python revisar/ver_mate.py m.jpg A1:60:1140:80:620:640
```

Enseña el recorte sobre el original, a oscuras, sobre negro y sobre amarillo. **En su pared original todo parece bien; los fallos salen a oscuras y en amarillo.** Mira ampliado: pelo, orejas, barba, filo de la ropa, dedos, micro.

### 4. Todo, y medir

`p5_mascaras.py` y después `revisar/consistencia.py`: **por debajo de 2,6 % en todos los planos**. Probada con dos episodios reales, esta receta da entre 0,5 y 1,5 %. Luego `ver_mate.py … seguidos` en pelo, micro y manos: seis fotogramas seguidos a oscuras.

## Qué hace por dentro, y por qué

| Paso | Qué hace | Qué pasa si falta |
| --- | --- | --- |
| Igualar la luz | La pared cambia un pelo de un fotograma a otro: se corrige entera y luego por zonas | Toda la pared «pesa» un 3 % y aparece un velo |
| Color de dentro | Color de lo que seguro es persona, llevado hacia el borde | El borde arrastra blanco o azul de la pared |
| Clave | Cuánto de cada punto es persona y cuánto pared | — |
| Confianza | Si la ropa y la pared se parecen, la clave no vale y manda la silueta afinada con los bordes de la imagen | Camisetas agujereadas |
| Pelo, pared de color | Clave de **tono** en una banda ancha alrededor de la cabeza | Mechones cortados |
| Pelo oscuro, pared clara | Lo claro y neutro que se ve entre los rizos es pared | Bolitas blancas entre el pelo al apagar la sala |
| Pelo canoso | Lo mismo, pero **solo en el borde** | Agujeros en la cabeza |
| Filo claro | El iPhone deja un borde **más claro** que la pared alrededor de la ropa oscura | Contorno blanco a oscuras |
| Huecos lisos | Trozo grande igual que la pared dentro de la silueta (hueco del brazo, entre dedos) | Pared clara pegada al codo |
| Piel | Su tono nunca se confunde con una pared neutra | Dedos a medias |
| Cara y barba | Van siempre enteras | Perilla blanca que parpadea |
| Promedio en el tiempo | Se promedia con 3 vecinos por lado **siguiendo el movimiento real** y solo donde coinciden en brillo **y en tono** | Temblor. Si solo miras el brillo, parches en las manos |
| Lo quieto | Una sola máscara, la media de todo el plano | Portátil que tiembla |
| Color completo (4:4:4) | Los fotogramas se guardan con el color a resolución entera | Dientes de sierra en los bordes |
| Mismo color de cine | Pared y personas se etalonan con la misma fórmula | El recorte canta |

## Trampas y arreglos (todo esto nos pasó)

| Lo que se ve | Causa | Arreglo |
| --- | --- | --- |
| Pelo cortado a tijera | Recorte automático a secas | Este método |
| El cable del micro va y viene | La silueta lo pierde | `fijos` |
| Raya vertical en la manga | Un polígono de `fijos` se pasa del poste | Ceñirlo |
| Mancha azul entre dos personas | Pared mal reconstruida ahí | Más `CLAVES`, o quitar a la segunda persona del encuadre |
| Se ve doble al mover la cámara | La pared de detrás todavía tiene el micro o el portátil | Lo hace solo el final del paso 5. Si queda algo, repásalo con `cv2.inpaint` |
| Un mueble del fondo parpadea al apagar la sala | Vision lo mete en la silueta a ratos | `no_pared`. `p5` avisa si ve algo así |
| La ropa se confunde con el mueble de detrás | Mismo color | `ejemplos/dani-escarra/tela.py` |
| Portátil del color de la pared | No hay diferencia que medir | `fijos` si no se mueve |
| Metal o pelo con reflejo del color de la pared | La luz rebota | `ejemplos/antonio-moar/mate.py`: guarda qué es metal y pelo, y el motor le quita el azul cuando la pared cambia de color |
| Mechones a contraluz del color de la pared que quedan como flotando | El pelo tiene el mismo tono que el fondo: la clave no los distingue bien | Es el caso más difícil. La receta general lo deja aceptable; si se nota, usa la de `ejemplos/antonio-moar/mate.py`, hecha para ese caso |
| El plano hace un zoom lento | Está puesto en el montaje original | `ejemplos/dani-escarra/estab.py` lo deshace antes de recortar |

## Reglas que no se saltan

- **Nunca le cambies el fondo a nadie.** La persona se queda en su sala de verdad; la máscara solo sirve para meter texto entre ella y su pared. Sustituir el fondo se probó y no gustó nada.
- **Nada de luz de contorno añadida.** Parece un recorte.
- **No digas «revisado» si solo has mirado hojas pequeñas.** Nos pasó dos veces. Se mide y se amplía al 200 %.
- **3 procesos como mucho** con 16 GB de memoria (se elige solo). Con 8 se llenó la memoria, luego el disco, y el Mac se apagó. Si paras una tanda, cierra también los procesos hijos: `pkill -f p5_mascaras`.

## Si Apple Vision no está disponible

En un Mac Intel el instalador lo comprueba y pone la alternativa que funcione: ver `09-mac-intel.md`. En Windows o Linux habría que sustituir `herr/recorta` por algo que deje las mismas carpetas: `s/` y `p/`, en PNG gris con el mismo nombre que el fotograma (`herr/recorta_onnx.py` ya las hace), y `caras.json` con las cajas de las caras. **Eso no lo hemos probado.**
