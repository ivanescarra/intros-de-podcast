# Intros de podcast con el texto dentro del plató

Para que tu Claude haga intros de podcast como las de Dani Escarrà, Antonio Moar y John Prime: las frases del episodio aparecen **en la pared de verdad**, detrás de la persona y del micro, y la luz de la sala cambia con lo que se dice.

![Una intro, fotograma a fotograma](referencias/hojas/dani-escarra.jpg)

**Vídeos de referencia:** https://drive.google.com/drive/folders/1hq7ySrxXasS8SA0wx1cSNEZgBL_nOoal

## Qué necesitas

- Un Mac con macOS 14 (Sonoma) o posterior y unos 25 GB libres. Vale con **chip M** y vale un **Intel** (por ejemplo, un i9 de 2019): el instalador detecta cuál es y se adapta. En Intel hace lo mismo, pero tarda bastante más.
- [Claude Code](https://claude.com/claude-code), Google Chrome, `ffmpeg` y Node. Si ya usas HyperFrames, casi seguro que lo tienes.
- El episodio **entero**, con **cámara fija** y algo de **pared libre** al lado de quien habla. Sirve el vídeo ya publicado, a 1080p.

## Cómo empezar

1. Descarga el repositorio (o el `.zip` que hay en la misma carpeta de Drive) y abre Claude Code dentro de la carpeta.
2. Pega esto:

> Lee CLAUDE.md, la skill intro-podcast y las guías 03 y 07 enteras, y la 09 si este Mac es Intel. Ejecuta ./instalar.sh y dime si falta algo. Después descarga las intros de la carpeta de referencia, analízalas como dice referencias/LEEME.md y explícame en cinco frases qué tienen en común y cómo están hechas las máscaras. No montes nada todavía.

3. Cuando te conteste bien, la primera prueba:

> Haz la intro de este episodio del podcast de Dani Escarrà: [RUTA DEL VÍDEO]. Título del episodio: […]. Invitado y quién es: […]. Primero propónme las frases en una tabla y espera mi OK. Después móntala entera y revísala con la lista de la guía 06 antes de enseñármela.

Para esa prueba, mejor un episodio distinto del 1, o frases distintas: del 1 ya hay una intro hecha.

## Qué vas a tener que decidir tú

Las frases (te las propone), la música, y el título y los nombres del rótulo. Lo demás lo hace él.

## Qué hay dentro

| Carpeta | Para qué |
| --- | --- |
| `guia/` | El método, paso a paso, y los errores ya cometidos |
| `plantilla/` | El código listo para usar |
| `ejemplos/` | El código real de las intros anteriores |
| `referencias/` | Hojas de fotogramas y desglose de cada intro |

## Lo que está probado y lo que no

- **Probado:** la plantilla entera, de principio a fin, con tres frases del podcast de Dani (pared blanca), y las máscaras también con el de Antonio Moar (pared azul).
- **Probado a medias:** Mac Intel. El camino que usa (transcripción por procesador y los dos recortes alternativos) está probado de principio a fin, pero forzándolo en un Mac con chip M. En un Intel de verdad todavía no se ha ejecutado.
- **Sin probar:** el montaje completo dentro de HyperFrames con estas máscaras. En Windows no funciona.

La música de las referencias es comercial y no va incluida. Three.js es MIT e Inter es SIL OFL.
