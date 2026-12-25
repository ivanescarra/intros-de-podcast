#!/bin/zsh
# cadena completa (v2 de Moar): base → caras → 2,5D → caras → composición → render (todo + detrás) → post → mezcla
set -e
cd "$(dirname "$0")"
PY=~/.local/share/kokoro312/bin/python
$PY -I base_v4.py | head -1
~/editor-de-video/herramientas/caras assets/base_v4.mp4 render/caras_v4.json 10
~/editor-de-video/herramientas/silueta assets/base_v4.mp4 960 540 > render/base_mascara.gray
$PY -I paralaje.py | tail -1                       # v2: 2,5D → assets/base_v5.mp4
~/editor-de-video/herramientas/caras assets/base_v5.mp4 render/caras_v5.json 10
$PY -I construir_v4.py | tail -1
npx --yes hyperframes@0.8.153 render -o render/v4_todo.mp4 --fps 24 -q delivery > render/render_v4_todo.log 2>&1
npx --yes hyperframes@0.8.153 render -o render/v4_detras.mov --format mov --fps 24 --variables '{"capa":"detras"}' > render/render_v4_detras.log 2>&1
rm -f render/v4_mascara.mp4
$PY -I post_v4.py
$PY -I mezcla_v4.py
