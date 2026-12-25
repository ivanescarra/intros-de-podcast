#!/bin/zsh
# Prepara todo dentro de esta carpeta. Vale para Mac con chip M y para Mac Intel. Se puede ejecutar las veces que haga falta.
set -e; cd "$(dirname "$0")"; export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"; mal=0; A=$(uname -m)
di(){ print -P "%F{$1}$2%f"; }
[[ "$(uname -s)" == Darwin ]] || { di red "Esto necesita un Mac. Ver el final de guia/03-mascaras.md"; exit 1; }
[[ ${$(sw_vers -productVersion)%%.*} -ge 14 ]] || { di red "Tienes macOS $(sw_vers -productVersion) y hace falta el 14 (Sonoma) o posterior. Un Mac de 2019 lo admite: Ajustes del Sistema → General → Actualización de software"; exit 1; }
if [[ $A == arm64 && "$(sysctl -n sysctl.proc_translated 2>/dev/null)" == 1 ]]; then di red "Esta Terminal corre en modo Rosetta. Ábrela en modo normal"; exit 1; fi
di cyan "Mac $( [[ $A == arm64 ]] && echo 'con chip M' || echo Intel ), $(( $(sysctl -n hw.memsize) / 1073741824 )) GB de memoria, macOS $(sw_vers -productVersion)"
for x in ffmpeg node npm; do command -v $x >/dev/null || { di red "Falta $x.  Con Homebrew:  brew install ${x/npm/node}"; mal=1; }; done
command -v swiftc >/dev/null && xcode-select -p >/dev/null 2>&1 || { di red "Faltan las herramientas de Apple:  xcode-select --install"; mal=1; }
[[ -d "/Applications/Google Chrome.app" || -d "/Applications/Chromium.app" || -d "/Applications/Brave Browser.app" || -d "/Applications/Microsoft Edge.app" || -n "$CHROME" ]] || { di red "Falta Google Chrome (el motor dibuja con él)"; mal=1; }
[[ $mal == 1 ]] && exit 1
pon(){ if command -v uv >/dev/null; then uv pip install -q --only-binary :all: --python .venv/bin/python "$@"; else .venv/bin/python -m pip install -q --only-binary :all: "$@"; fi; }
cd plantilla
if [[ -x .venv/bin/python && "$(.venv/bin/python -c 'import platform;print(platform.machine())')" != $A ]]; then rm -rf .venv; fi
if [[ ! -x .venv/bin/python ]]; then
  if command -v uv >/dev/null; then uv venv -q --python 3.12 .venv; else P=$(command -v python3.12 || command -v python3.13 || true); [[ -n "$P" ]] || { di red "Falta Python 3.12: instálalo de python.org/downloads, o instala uv (docs.astral.sh/uv)"; exit 1; }; $P -m venv .venv; fi
fi
di cyan "Python…"; pon -r ../requirements.txt
di cyan "Motor…"; npm install --silent --no-audit --no-fund
di cyan "Recortador…"; swiftc -O herr/recorta.swift -o herr/recorta 2>/dev/null || { di red "No compila herr/recorta.swift. Actualiza las herramientas de Apple:  xcode-select --install"; exit 1; }
.venv/bin/python sfx/sintetizar.py
# ¿Funciona Apple Vision en ESTE Mac? Se prueba con una foto con personas, no se da por hecho
t=$(mktemp -d); mkdir $t/i; cp ../referencias/prueba-recorte.jpg $t/i/; rm -f herr/usar_onnx
cuenta(){ .venv/bin/python -c "import cv2,sys;m=cv2.imread(sys.argv[1],0);sys.exit(0 if m is not None and .05<(m>127).mean()<.9 else 1)" "$1" 2>/dev/null; }
if herr/recorta sujeto $t/i $t/s >$t/log 2>&1 && cuenta $t/s/prueba-recorte.png; then
  if grep -q AVISO $t/log; then di yellow "Recorte: va el método antiguo de Apple, que solo ve personas. Declara el micro y el portátil en «fijos» (guia/03-mascaras.md)"; else di green "Recorte: Apple Vision funciona"; fi
else
  di yellow "Recorte: Apple Vision no funciona en este Mac. Pongo la alternativa"; .venv/bin/python -c "import onnxruntime" 2>/dev/null || pon onnxruntime
  .venv/bin/python herr/recorta_onnx.py $t/i $t/o && cuenta $t/o/prueba-recorte.png && touch herr/usar_onnx && di green "Recorte: funciona la alternativa. Solo ve personas: declara el micro y el portátil en «fijos»" || { di red "Tampoco funciona la alternativa. Copia este mensaje y pregúntale a Claude"; cat $t/log; exit 1; }
fi
herr/recorta caras $t/i $t/c.json >/dev/null 2>&1 && grep -q '\[\[' $t/c.json || di yellow "No detecta caras: las máscaras del pelo saldrán peor. Díselo a Claude"
rm -rf $t
if [[ $A == arm64 ]]; then di green "Listo. La primera transcripción descarga el modelo (unos 3 GB)."; else di green "Listo. La primera transcripción descarga el modelo (unos 1,6 GB). En un Intel las máscaras y la transcripción tardan bastante: enchúfalo y déjalo trabajar."; fi
df -g . | awk 'NR==2{if($4<25)print "Ojo: quedan "$4" GB libres. Una intro entera ocupa unos 10-15 GB mientras se trabaja."}'
