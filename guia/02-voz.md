# 02 · Voz: cortes, limpieza y sincronía

## Pasos

1. Pon los tiempos en `FRASES` (`episodio.py`). Cada frase puede tener varios trozos si quitas pausas o muletillas: `("B", [(1516.38,1517.18,.05), (1517.62,1520.10,.13)])`. El tercer número es el silencio que se deja detrás.
2. `p2_voz.py bordes`: enseña la energía cada 20 ms alrededor de cada corte. **La barra es el corte.** A su izquierda, en la entrada, y a su derecha, en la salida, tiene que haber −45 dB o menos.
3. `p2_voz.py limpiar` → sube `trabajo/voz_para_limpiar.wav` a Adobe Podcast (podcast.adobe.com/enhance), baja el resultado y pon su ruta en `VOZ_LIMPIA`. Solo van los trozos elegidos: la cuenta gratuita sobra.
4. `p2_voz.py` monta la voz. `p6_palabras.py` da el segundo de cada palabra.

## Reglas

- **Se corta en silencio real, medido.** Whisper no vale como prueba: adelanta hasta 0,4 s la primera palabra tras un silencio, y si le falta contexto se inventa un «que» al principio.
- **La última vocal, entera.** A «un euro» le faltaban 80 ms de la «o» y se oía. Da 30-60 ms más de los que crees.
- **Fundidos de 12 ms al entrar y 25 ms al salir.** Con 40 ms suena cortado.
- **Pausas internas de más de 0,40 s → 0,24 s.** El salto de imagen se tapa con un pequeño acercamiento (`salto: 44` en el encuadre).
- **Quitar una muletilla puede comerse la palabra de al lado.** Quitar «y tal» se llevó «pasta». Prueba el corte solo, transcribiéndolo con medio segundo de silencio a cada lado.
- **Ni silencio digital ni chasquidos** detrás de una frase: 30 ms de cero absoluto en mitad de la sala se notan.
- **Entre pregunta y respuesta, un respiro natural** (0,13-0,25 s).
- Adobe: **0 ms de desfase** y 8-15 dB menos de ruido con voces de micro. **Destroza a quien habla lejos del micro**: le cambia palabras. Compara siempre transcribiendo el original y la versión limpia.

## La trampa de la sincronía

Al cortar con ffmpeg, el vídeo se redondea al fotograma y el audio no. Con 15-27 trozos encadenados, **la voz acabó 0,46 s por delante de los labios**. Por eso aquí cada trozo dura un número entero de fotogramas y la voz se coloca muestra a muestra en el instante exacto de su imagen. `revisar/final.py` lo mide sobre el vídeo acabado: menos de 20 ms en todos los planos.

**Respeta los fps del archivo.** Si es 24, se monta a 24. Convertir da tirones.
