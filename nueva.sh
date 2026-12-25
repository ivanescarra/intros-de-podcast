#!/bin/zsh
# nueva.sh nombre [ruta del episodio] → intros/<nombre>/, una copia limpia de la plantilla para trabajar. La plantilla no se toca nunca
set -e; cd "$(dirname "$0")"; [[ -n "$1" ]] || { echo "uso: ./nueva.sh dani-episodio-2 /ruta/episodio.mp4"; exit 1; }; D="intros/$1"; [[ -e "$D" ]] && { echo "ya existe $D"; exit 1; }
[[ -x plantilla/.venv/bin/python ]] || { echo "primero ./instalar.sh"; exit 1; }
mkdir -p "$D"; rsync -a --exclude trabajo --exclude .venv --exclude node_modules --exclude 'fuente/*' plantilla/ "$D/"; ln -s ../../plantilla/.venv "$D/.venv"; ln -s ../../plantilla/node_modules "$D/node_modules"; mkdir -p "$D/fuente"
[[ -n "$2" ]] && ln -s "${2:A}" "$D/fuente/episodio.mp4"; [[ -f PREFERENCIAS.md ]] || printf '# Preferencias de la persona\n\nCada corrección, con sus palabras y la fecha. Se lee entero antes de empezar otra intro.\n' > PREFERENCIAS.md
[[ -n "$2" ]] && ffmpeg -hide_banner -i "$2" 2>&1 | grep -E "Duration|Video:|Audio:" || true; echo "→ $D"
