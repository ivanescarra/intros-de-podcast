# 08 · HyperFrames: dónde encaja

Tú ya trabajas con HyperFrames. Hay tres maneras de combinarlo con esto, de más a menos recomendable **para este estilo**.

## A. Usar el motor de la plantilla (recomendado)

El estilo actual no está hecho con HyperFrames, sino con un motor propio en Three.js (`plantilla/motor/`). Motivo: el texto tiene que estar **dentro** de la sala, con perspectiva, recibir su luz, y la pared tiene que apagarse, teñirse o enfocarse **sin tocar a la persona**. Eso son sombreadores, y todo sale de la misma cámara. Se ve fotograma a fotograma igual que en HyperFrames: cada imagen depende solo de su número.

HyperFrames te sigue sirviendo para diseñar un objeto o una animación suelta y traértela como imagen o como idea.

## B. Tus composiciones de HyperFrames, con estas máscaras

Si prefieres montar en HyperFrames, lo que de verdad te falta son las máscaras. Haz los pasos 1-5 y saca cada plano:

```bash
.venv/bin/python extra_hyperframes.py A1
```

Salen `A1_pared.jpg` (la sala vacía) y `A1_gente.webm` (la persona y el micro, con transparencia). Tres capas, mismo tamaño, mismo `data-start`:

```html
<img id="pared" src="A1_pared.jpg" style="position:absolute;inset:0;width:1920px;height:1080px;z-index:1">
<h1 id="texto" style="position:absolute;z-index:2;…">QUÉ BUENO SOY</h1>
<div style="position:absolute;inset:0;z-index:3">
  <video id="gente" src="A1_gente.webm" data-start="0" data-duration="5.3" data-media-start="0.333" data-track-index="1" muted playsinline></video>
</div>
```

- `data-media-start` = `primero / fps` de ese plano en `trabajo/tiempos.json` (el archivo trae 10 fotogramas de margen).
- Para apagar la sala, anima `filter: brightness()` **en la pared**, nunca en el conjunto. Esa es la gracia.
- La opacidad y los movimientos, en el `div` de fuera, no en el `<video>`.
- **No uses `remove-background` para esto**: es un recorte automático, con todos los fallos de la guía 03.

El `.webm` está comprobado: sale con su transparencia. El montaje completo en HyperFrames con estas capas **no lo hemos renderizado**; revísalo con más cuidado.

## C. El estilo anterior, hecho entero en HyperFrames (solo como plan B)

**No lo mezcles con el estilo de las referencias ni partas de él.** Está aquí por si un episodio no permite hacer el plató.

`ejemplos/hyperframes-octubre/` es la cadena con la que se hicieron las primeras intros (John Prime v5, aprobada, y Moar v2): textos palabra a palabra, zoom a la cara, animaciones a pantalla completa y **solo tres palabras** detrás de la persona. Se renderiza dos veces, todo y solo la capa de detrás (`--variables '{"capa":"detras"}'` con `--format mov`), y `post_v4.py` las junta con la silueta.

Es más rápido y vale para episodios **con cámara en mano o sin pared con aire**, donde el estilo del plató no se puede hacer.
