# 09 · Si el Mac es Intel (por ejemplo, un i9 de 2019)

`uname -m` dice `x86_64` en los Intel y `arm64` en los de chip M. **La plantilla lo detecta sola**: las órdenes son las mismas. Esto es lo que cambia por dentro y lo que te toca hacer a ti.

## Antes de instalar

- **macOS 14 (Sonoma) o posterior.** Un Mac de 2019 lo admite. Si tiene uno anterior, la persona tiene que actualizarlo desde Ajustes del Sistema → General → Actualización de software. No lo hagas tú.
- **25 GB libres** y el portátil **enchufado**.
- Si `brew` tarda muchísimo o falla, no insistas: `ffmpeg` y `node` ya los tendrá si usa HyperFrames; Python se instala desde python.org o con `uv`.

## Qué cambia

| Pieza | Chip M | Intel |
| --- | --- | --- |
| Transcripción | Whisper large-v3 por la gráfica | Whisper large-v3-turbo por el procesador (`faster-whisper`). Mismo formato y misma calidad para esto |
| Recorte inicial | Apple Vision: personas **y** lo que hay delante | `instalar.sh` **lo prueba** y elige: 1) lo mismo, si funciona; 2) el método antiguo de Apple, solo personas; 3) una red que va por el procesador, solo personas |
| Procesos a la vez | Según la memoria: 3 con 16 GB, 6 con 32 | Igual |
| Render | 4 pestañas de Chrome | 2 |

Con los casos 2 y 3 **el micro, el portátil y los vasos no se recortan solos**: hay que declararlos en `fijos` (y la mesa, en `opaco`). Se ve enseguida: en `trabajo/hojas/paredes.jpg` aparecen el micro o el portátil dibujados en la pared. Sin declararlos, el texto les pasa por encima.

```bash
.venv/bin/python revisar/cuadricula.py A1:30 1400:700:520:380
```

Enseña ese trozo ampliado con los píxeles numerados. Saca 15-30 puntos por pieza, siguiendo el contorno. Son cinco minutos por cámara y además no tiembla nunca.

Con los tres métodos el resultado final es prácticamente el mismo, porque el borde lo calcula `p5` contra la pared, no el recorte. Medido con los mismos planos: temblor de 1,0-2,2 % con el método antiguo de Apple y de 1,1-2,1 % con la red.

## Cómo no eternizarse

Un i9 de 2019 hace cada paso **entre dos y cuatro veces más lento** que el M4 donde se midieron los tiempos. Es una estimación: no se ha probado en un Intel de verdad.

- **No transcribas el episodio entero si está en YouTube.** Baja sus subtítulos automáticos para leerlo y elegir frases:
  `yt-dlp --write-auto-subs --sub-langs "es.*,es" --sub-format json3 --skip-download ENLACE`
  Luego afina solo los trozos elegidos, que tarda segundos: `.venv/bin/python p1_transcribir.py tramo 900 960`
- Si hay que transcribirlo entero, déjalo en segundo plano: una hora de audio puede tardar una hora o más.
- **Prueba las máscaras con dos fotogramas** antes de lanzar todo. En un Intel, repetir `p5` entero duele. Lánzalo por planos (`p5_mascaras.py A1 A2`) y deja el resto para cuando no se use el ordenador:

```bash
caffeinate -i .venv/bin/python p5_mascaras.py
```

- `CLAVES=250` en el paso 4 suele bastar si la gente se mueve.
- **Se calentará y sonará el ventilador.** Es normal. Si va a tirones, `NP=2`.
- Para diseñar escenas usa `render.mjs fotos`, no `video`: son unos segundos.

## Si algo falla

| Mensaje | Qué hacer |
| --- | --- |
| `Apple Vision no funciona en este Mac` | Vuelve a ejecutar `./instalar.sh`: pone la red alternativa |
| `Tampoco funciona la alternativa` | Falta internet para bajar la red (168 MB), o `onnxruntime`. Lee el mensaje entero |
| `No detecta caras` | Las zonas de pelo y barba salen peor. Rellena a mano `trabajo/planos/<id>/caras.json`: `{"0000": [[x, y, ancho, alto]]}`, de cejas a barbilla; con el primer fotograma vale para todo el plano |
| `Error creating WebGL context` | `ANGLE=gl node motor/render.mjs …`, y si no, `ANGLE=swiftshader` (muy lento, pero va) |
| `No matching distribution` o `no usable wheels` | macOS anterior al 14, o un Python que no es el 3.12 |

Lo que arregles, apúntalo en `PREFERENCIAS.md` bajo «Este Mac», para no volver a tropezar.
