#!/bin/zsh
# Prepara todo dentro de esta carpeta. Se puede ejecutar las veces que haga falta.
set -e; cd "$(dirname "$0")"; export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"; mal=0
di(){ print -P "%F{$1}$2%f"; }
[[ "$(uname -s)" == Darwin && "$(uname -m)" == arm64 ]] || { di red "Esto necesita un Mac con chip M (Apple Vision para los recortes y mlx para transcribir). Ver el final de guia/03-mascaras.md"; exit 1; }
[[ ${$(sw_vers -productVersion)%%.*} -ge 14 ]] || { di red "Hace falta macOS 14 o posterior"; exit 1; }
for x in ffmpeg node npm; do command -v $x >/dev/null || { di red "Falta $x.  Con Homebrew:  brew install ${x/npm/node}"; mal=1; }; done
command -v swiftc >/dev/null || { di red "Faltan las herramientas de Apple:  xcode-select --install"; mal=1; }
[[ -d "/Applications/Google Chrome.app" || -d "/Applications/Chromium.app" || -d "/Applications/Brave Browser.app" || -d "/Applications/Microsoft Edge.app" || -n "$CHROME" ]] || { di red "Falta Google Chrome (el motor dibuja con él)"; mal=1; }
[[ $mal == 1 ]] && exit 1
cd plantilla
if [[ ! -x .venv/bin/python ]]; then
  if command -v uv >/dev/null; then uv venv -q --python 3.12 .venv; else P=$(command -v python3.12 || command -v python3.13 || command -v python3.11 || true); [[ -n "$P" ]] || { di red "Falta Python 3.12.  brew install python@3.12  (o instala uv)"; exit 1; }; $P -m venv .venv; fi
fi
di cyan "Python…"; if command -v uv >/dev/null; then uv pip install -q --python .venv/bin/python -r ../requirements.txt; else .venv/bin/python -m pip install -q -r ../requirements.txt; fi
di cyan "Motor…"; npm install --silent --no-audit --no-fund
di cyan "Recortador…"; swiftc -O herr/recorta.swift -o herr/recorta
.venv/bin/python sfx/sintetizar.py
.venv/bin/python -c "import cv2,scipy,mlx_whisper" && di green "Listo. La primera transcripción descarga el modelo de Whisper (unos 3 GB)."
df -g . | awk 'NR==2{if($4<25)print "Ojo: quedan "$4" GB libres. Una intro entera ocupa unos 10-15 GB mientras se trabaja."}'
