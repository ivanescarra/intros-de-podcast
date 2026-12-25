# 05 · Música y efectos

## Música

- **La elige la persona.** Si no dice nada, propón dos o tres y explica por qué. En las nuestras: *Experience* (Einaudi), *Succession* ralentizada, *Freedom*. Son comerciales: **YouTube puede reclamarlas. Avísalo siempre.**
- **Una sola pista, de principio a fin, sin huecos.** «Es muy importante que siga.»
- **Nivel fijo.** Nada reacciona a la voz: ni ducking ni compresor en el máster. Que la música suba y baje con la voz se oye y molesta. La compresión va solo en la voz.
- **El golpe fuerte de la pista cae con el nombre.** `p7_mezcla.py musica pista.mp3` da los segundos donde rompe. Pon el elegido en `PULSO` y la pista se coloca sola.
- Voz **9 dB o más** por encima de la música en cada frase. Total, **−14 LUFS**, pico por debajo de −1 dB. No la subas más: satura y cansa.

## Efectos

> **Ningún sonido con tono sostenido entre 400 Hz y 6 kHz.** Riser, golpe metálico, «ding», bips en ráfaga, whoosh que silba: suenan a **alarma**. Lo dijeron dos veces. `p7_mezcla.py` los busca y avisa.

- Lo que vale: **golpe grave de cine**, golpe seco corto y whoosh de ruido. `sfx/sintetizar.py` los fabrica, sin derechos.
- **El whoosh, solo si algo se mueve en pantalla**, con su pico en el momento de más velocidad. Sobre un texto que aparece quieto «queda fatal».
- **El golpe, en el fotograma exacto** de la palabra o del objeto. Si tapa una palabra corta, ponlo justo detrás: un golpe se comió el «tú» de «ya no eres tú».
- **Pocos y sutiles**: entre −11 y −21 dB respecto a la voz. Uno o dos por frase como mucho. Si uno llama la atención, sobra volumen.
- Los sonidos de pocos milisegundos se ajustan por **pico**, no por nivel medio.
