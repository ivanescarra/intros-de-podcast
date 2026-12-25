# 04 · Diseñar las escenas

Una escena por frase. Se escriben en `plantilla/motor/js/escenas.js` con las piezas de `director.js`. El ejemplo que trae son tres frases reales: léelo antes de escribir la tuya, y luego lee `ejemplos/dani-escarra/js/main.js` y `ejemplos/antonio-moar/js/main.js`, que son intros enteras.

## La idea que lo sostiene todo

**El texto vive en la sala.** Está entre la pared y la persona, la persona y el micro lo tapan, la cámara se mueve y el texto se mueve menos que la gente, y la luz de la sala cambia con lo que se dice. Si una frase podría ser un subtítulo puesto encima, está mal.

Busca **una idea para toda la intro** que salga de esa sala. En la de Dani, la pared de ladrillo blanco era un club de comedia: foco, público a oscuras, neón. En la del podcast #3, el piso: casa, puertas, carteles de SE ALQUILA.

## Antes de escribir código

Haz esta tabla, una fila por frase:

| Frase | Palabra que manda | Objeto (uno) | Luz | Letra | Cómo sale |
| --- | --- | --- | --- | --- | --- |
| No es miedo escénico, es que estás nervioso | NERVIOSO | Carnet con la L | Normal → foco | Pintada en la pared; «nervioso» tiembla | Latido que cruza la pared |
| Muere a los 30 y lo entierran a los 75 | 30 / 75 | Pulso que se queda plano | La sala pierde el color | Serif | Línea plana que se abre |
| Un tío con fracaso vale oro | ORO | Currículum rechazado | La sala se vuelve dorada | Condensada | Barrido de luz dorada |

## La letra según el tono

| `letra` | Para qué | Tamaño a 1080p |
| --- | --- | --- |
| `serif` (Bodoni 72 negrita, en minúscula) | Contar, confesar, unir | 90-160 px |
| `cond` (Helvetica condensada negra, estirada) | Sentenciar: LOCURA, NO VALGO | 520-960 px de **ancho** (`ancho`) |
| `sans` (Inter extranegrita) | Cifras de golpe | 170-390 px |
| `fina` (Helvetica Neue fina) | Contadores | 200-300 px |
| `ital` | Una pregunta, un pensamiento | 110-180 px |
| `mano` (SignPainter) | Un apunte al margen | 80-90 px |

- **Crema (`#f7f1e6`) y grande**, con su sombra ancha. En la v1 el texto se apagaba con la sala y costaba leerlo.
- **Un color de acento por frase**, en la palabra que manda. Sobre pared roja, las cifras en crema: rojo sobre rojo se pierde.
- **Pared clara encendida → `lado:'pared'`** (texto oscuro pintado en el ladrillo). **Sala apagada → texto claro** que flota.
- **Trozos de 1-4 palabras.** Cada palabra entra con la voz o hasta 0,2 s antes, y **aguanta hasta que cambia la idea**. Nada por debajo de 0,5 s en pantalla.
- **La frase corta va en el hueco libre.** Solo una palabra gigante puede quedar tapada en parte, y como mucho en sus últimas letras.
- **Nunca encima de una cara**, y nunca detrás de unas manos que se mueven: no se lee.
- Por encima del codo del brazo del micro, o empezando después de él.
- **No taches una negación**: «NO EN EL GIMNASIO» tachado dice lo contrario.

## La luz

- Cambia **cuando la frase lo pide**: rojo que late con «corazón», frío con «no valgo nada», foco con «público», dorado con «oro».
- **A oscuras solo con motivo, y dejando ver a quien habla.** «Hay algunos oscuros que no sé por qué has metido»: eso nos dijeron.
- Entre frases no hay fundidos a negro. El único es el del final.
- `luz({pared, gente, foco:{x,y,r,amb,col}, tinte, tinteGente})`. Con foco, `pared` entre .5 y .7 y `amb` entre .06 y .17.

## La cámara

- **No para nunca**: empuje lento (`z: t*20…t*40`) y un poco de deriva lateral.
- **Golpe de cámara** solo en la palabra clave.
- `encuadre('A1',{x,y,w})`: qué trozo del vídeo se ve. Con `w` 1800 hay margen; con 1920 asoma el borde en cuanto se mueve.
- Encuadra con la cara medida (`trabajo/planos/<id>/caras.json`), no a ojo: con un valor común para todos salió una cabeza cortada.
- Si el episodio **cambia de cámara a media palabra**, `p3` ya hace dos planos. No repitas el último fotograma: **una cara congelada se ve al instante**.

## Un objeto por idea

- Dibujados en 2D (`lienzo` + `tarjeta`) y puestos en 3D, o con sombreador (`lamina`). En `objetos.js` hay carnet, estrellas, latido, neón, termómetro, público de espaldas, lluvia, grietas, foco, micro, borrón y brochazo. En `ejemplos/` hay más: billetes, puertas, lápida, reloj de arena, avión, chat, currículum, barra de pesas.
- **Dibuja uno nuevo para cada episodio.** No repitas los de otra intro: se nota.
- Lo que se mueve, se mueve con peso: entra rápido y frena; cae con gravedad y gira.
- **Alinea bien.** Unos muñecos descolocados entre dos filas los vieron a la primera.
- Si dibujas algo que no es real (una captura, un documento), **díselo a la persona al entregar**.

## Las transiciones

Nacen de lo que acaba de pasar y **no se repiten** en la misma intro. 0,35-0,6 s.

| `transicion('B', …)` | Qué hace | Cuándo |
| --- | --- | --- |
| `linea` | Una línea cruza, se enciende y el plano nuevo se abre desde ella | Tras un pulso, un corte |
| `hueco` | Se entra por el agujero de una letra (`letra: () => [linea, 1]`) | Tras una palabra gigante con O, A, D |
| `cruce` | Alguien pasa por delante de la cámara | Público, calle |
| `tinta` | Se quema y se abre | Algo que se acaba |
| `puntos` | Puntos que crecen | Cifras, multitud |
| `casillas` | Casillas que se giran | Listas, planes |
| `escaner` | Barrido con filo azul | IA, datos |
| `arena` | La imagen cae en granos | Tiempo |
| `luz` | Barrido de luz dorada | Oro, éxito |
| `tiron` | El plano sale y entra el siguiente | Cambio de tema |
| `tiras` | Rastros horizontales | Prisa. Úsala una vez |
| `fundido` | Disolución | Casi nunca |

## El cierre

Es lo que más se corrigió: «demasiado corto… casi no se nota el cambio». Lo hace `cierre({...})`, con estos tiempos:

1. La última frase es una pregunta sin respuesta. **0,1 s de mirada** después de la última palabra.
2. **Fundido a negro de 0,6 s.** La música se va detrás.
3. **0,3 s en negro.**
4. **El nombre, de golpe**: entra grande y se asienta en 0,4 s, con el impacto en ese mismo fotograma y la música que vuelve entera, 6 dB más alta, en su pulso más fuerte.
5. **5 s de rótulo**: nombre del invitado · quién es · título del episodio · podcast y número.

Un vídeo que no es podcast (un monólogo de YouTube) **no lleva este cierre**: el último trozo corta en seco y entra el vídeo.

## Ver lo que haces

```bash
node motor/render.mjs fotos "A:0.5,A:1.8,A:3,A:4.6"
```

Mira la hoja, corrige y repite. Cuando todas las escenas estén bien por separado:

```bash
N=4 node motor/render.mjs video trabajo/mudo.mp4
```
