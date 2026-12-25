"""Intro Antonio Moar (plantilla v4 de John) — composición HyperFrames sobre assets/base_v4.mp4.
Novedades frente a la v3: rótulo de apertura con la pregunta-hilo, rótulo de John, palabras gigantes DETRÁS de John
(capa aparte: variable capa=detras, se compone con la silueta en post_v4.py), transición moneda → «la trampa»,
transiciones de atravesar la imagen y barridos, saltos de zoom que tapan los cortes de pausa.
Uso: python -I construir_v4.py → index.html + render/eventos_v4.json
"""
import json, os, re, statistics, unicodedata
import numpy as np

P = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 1080
TL = json.load(open(os.path.join(P, "render", "timeline_v4.json")))
CARAS = json.load(open(os.path.join(P, "render", "caras_v5.json")))["muestras"]  # caras sobre la base 2,5D
PLANOS = json.load(open(os.path.join(P, "render", "planos.json")))["cambios_de_camara"]  # fotograma exacto de cada cambio de cámara (paralaje.py)
SRCW = [w for s in json.load(open(os.path.join(P, "transcript.json")))["segments"] for w in s.get("words", [])]
VOZ = np.fromfile(os.path.join(P, "render", "voz_v4.f32"), dtype=np.float32).reshape(-1, 2).mean(1)
OFF = 0.0                      # sin rótulo de apertura: Iván quiere que empiece Antonio hablando (con 1.7 vuelve el rótulo)
VOZ_LEN = round(TL[-1]["t"] + TL[-1]["dur"], 3)
VOZ_END = round(OFF + VOZ_LEN, 3)
SILENCIO, CIERRE = 1.4, 2.9
D = round(VOZ_END + SILENCIO + CIERRE, 2)
T = lambda x: f"{x:.3f}"

def norm(x):
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", x.lower()).encode("ascii", "ignore").decode())

def vdb(t):  # energía de la voz montada (t sin OFF)
    x = VOZ[int(t * 48000):int((t + 0.01) * 48000)]
    return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9) if len(x) else -99

# palabras de cada fragmento en tiempo de la intro, con el arranque corregido por energía
WORDS = {}
for c in TL:
    sa, sb = c["src_in"], c["src_in"] + c["dur"]
    for w in SRCW:
        if sa - 0.45 <= w["start"] < sb - 0.04 and w["end"] > sa + 0.02:
            t = max(c["t"], c["t"] + w["start"] - sa)
            if vdb(t) < -40:  # Whisper adelanta la palabra tras un silencio: se lleva al arranque real
                for k in range(60):
                    if vdb(t + k * 0.01) > -32:
                        t = t + k * 0.01; break
            WORDS.setdefault(c["clip"], []).append({"w": w["word"].strip(), "t": round(OFF + t, 3)})

def span(cid):
    cs = [c for c in TL if c["clip"] == cid]
    return OFF + cs[0]["t"], OFF + cs[-1]["t"] + cs[-1]["dur"]

def at(cid, key):
    n = 1
    if "#" in key:
        key, n = key.split("#"); n = int(n)
    hits = [w["t"] for w in WORDS[cid] if norm(w["w"]).startswith(key)]
    if len(hits) < n:
        raise SystemExit(f"no encuentro «{key}» en {cid}: {[w['w'] for w in WORDS[cid]]}")
    return hits[n - 1]

def faces(t0, t1):  # t global
    return [q for q in CARAS if t0 - OFF <= q["t"] < t1 - OFF and "x" in q]

def wide_frac(t0, t1):
    s = faces(t0, t1)
    return sum(q["w"] < 0.08 for q in s) / len(s) if s else 0

def origin(t0, t1):
    s = faces(t0, t1)
    john = [q for q in s if q["x"] + q["w"] / 2 > 0.4] or s
    if not john:
        return W // 2, H // 2
    return round(statistics.median(q["x"] + q["w"] / 2 for q in john) * W), round(statistics.median(q["y"] + q["h"] / 2 for q in john) * H)

# ---------------- guion visual ----------------
# estilos: n normal · a acento · s pequeño · x tachable · e emoji · D palabra gigante detrás de Antonio
TEXTOS = {
    1: [[("creo", "YO CREO QUE HE DADO", "n")]],
    2: [[("cuatro", "4 HIJOS", "n")], [("tres", "3 TRABAJAN", "n")], [("uno", "Y 1 ES", "n")], [("conferenciante", "CONFERENCIANTE", "a")]],
    3: [[("intentar", "CAMBIAR", "n")], [("sin", "SIN MANIPULAR", "a")], [("comportamiento", "LO QUE HACEN LOS DEMÁS", "s")]],
    4: [[("no", "LA IA NO CAMBIARÁ", "n")], [("hacemos", "LO QUE HACEMOS", "n")], [("cambiar#2", "CAMBIARÁ", "s")], [("somos", "LO QUE SOMOS", "a")]],
    5: [[("ia", "LA IA TE AYUDA", "n")], [("hijo", "A EDUCAR A UN HIJO", "n")], [("nunca", "PERO NUNCA HA TENIDO", "s")], [("ninguno", "NINGUNO", "a")]],
    6: [[("gente", "HAY GENTE QUE", "n")]],
    7: [[("anos", "LOS AÑOS QUE TIENES", "n")], [("son", "SON LOS QUE", "n")], [("quedan", "TE QUEDAN", "a")]],
    9: [[("fracaso", "UN TÍO CON FRACASO", "s")], [("vale", "VALE", "D"), ("oro", "ORO", "D")]],
    10: [[("contratar", "QUIERO CONTRATAR", "n")], [("persona", "UN GUARDAESPALDAS", "a")], [("ya", "AL QUE YA LE HAYAN", "s")], [("disparado", "DISPARADO", "n")]],
    11: [[("siempre", "YO SIEMPRE DIGO", "s")], [("avion", "NINGÚN AVIÓN", "a")]],
    12: [[("hay", "HAY UN", "n")], [("5", "5 %", "a")], [("decisiones", "DE DECISIONES", "n")], [("arquitectura", "MARCAN TU VIDA", "s")]],
    13: [[("musculo", "EL MÚSCULO SE CONSTRUYE CUANDO", "s")], [("descansas", "DESCANSAS", "D")]],
    14: [[("gustaria", "«ME GUSTARÍA»", "x")], [("quiero", "QUIERO", "D")]],
    15: [[("piensas", "¿PIENSAS IR AL ENTIERRO", "n")], [("alguien", "DE ALGUIEN QUE", "n")], [("tuyo", "NO FUE AL TUYO?", "a")]],
}
TACHAR = {14: ("quiero", -0.05)}  # (palabra que dispara el tachado, desfase)
DW = {9: 820, 13: 900, 14: 760}
PUNCH = {2: "conferenciante", 3: "manipular", 4: "somos", 5: "ninguno", 7: "quedan", 8: "82", 9: "oro",
         13: "descansas", 14: "quiero", 15: "tuyo"}
SHAKE = {9: "oro", 10: "disparado", 11: "turbulencias", 14: "quiero"}
c1a, c1b = span(1); c6a, c6b = span(6); c10a, c10b = span(10); c11a, c11b = span(11); c12a, c12b = span(12)
INS = {"conf": (at(1, "unas") - 0.06, c1b)}          # única cortinilla a pantalla completa: la escena 3D
OVER = {                                             # animaciones dentro del plano, con Antonio a la vista
    "lapidas": (at(6, "muere") - 0.06, c6b),
    "diana": (at(10, "guardaespaldas") - 0.3, c10b),
    "avion": (at(11, "ningun") - 0.1, c11b),
    "curva": (at(12, "5") - 0.06, c12b),
}

# ---------------- estilos ----------------
css = f"""
@font-face {{ font-family: "Inter"; src: url("assets/fonts/Inter-latin-var.woff2") format("woff2-variations"); font-weight: 100 900; unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+2074, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; font-display: block; }}
@font-face {{ font-family: "Inter"; src: url("assets/fonts/Inter-latinext-var.woff2") format("woff2-variations"); font-weight: 100 900; unicode-range: U+0100-024F, U+0259, U+1E00-1EFF, U+20A0-20AB, U+20AD-20CF, U+2113, U+2C60-2C7F, U+A720-A7FF; font-display: block; }}
:root {{ --y: #FFD23F; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
#root {{ position: relative; width: 100%; height: 100%; overflow: hidden; font-family: "Inter"; color: #fff; -webkit-font-smoothing: antialiased; }}
.full {{ position: absolute; inset: 0; }}
#push, #punch, #whip, #shake {{ position: absolute; inset: 0; will-change: transform; }}
#base {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
#vig {{ position: absolute; inset: 0; background: radial-gradient(1400px 900px at 50% 50%, transparent 52%, rgba(0,0,0,.55) 100%); z-index: 2; }}
#flash {{ position: absolute; inset: 0; background: radial-gradient(1200px 800px at 40% 45%, #fff6e8 0%, #ffd9a8 55%, #ff9d5c 100%); opacity: 0; z-index: 9; mix-blend-mode: screen; }}
.tb {{ position: absolute; z-index: 5; display: flex; flex-direction: column; gap: 6px; opacity: 0; }}
.tb.L {{ left: 90px; top: 50%; transform: translateY(-50%); align-items: flex-start; text-align: left; width: 700px; }}
.tb.T {{ left: 90px; top: 330px; align-items: flex-start; text-align: left; width: 760px; }}
.tb.B {{ left: 50%; top: 66%; transform: translate(-50%, -50%); align-items: center; text-align: center; width: 900px; }}
.tb.C {{ left: 50%; top: 40%; transform: translate(-50%, -50%); align-items: center; text-align: center; width: 820px; }}
.ln {{ display: flex; gap: 0; white-space: nowrap; align-items: baseline; }}
.tk {{ display: inline-block; opacity: 0; margin-right: 0.26em; }}
.tk:last-child {{ margin-right: 0; }}
.n {{ font-weight: 800; font-size: 64px; letter-spacing: -0.015em; line-height: 1.02; text-shadow: 0 4px 22px rgba(0,0,0,.6); }}
.s {{ font-weight: 700; font-size: 34px; letter-spacing: 0.14em; line-height: 1.2; color: rgba(255,255,255,.88); text-shadow: 0 3px 14px rgba(0,0,0,.6); }}
.a {{ font-weight: 900; font-size: 136px; letter-spacing: -0.035em; line-height: 0.95; color: var(--y); text-shadow: 0 6px 30px rgba(0,0,0,.55), 0 0 44px rgba(255,210,63,.28); }}
.e {{ font-size: 110px; line-height: 1; }}
.x {{ position: relative; font-weight: 800; font-size: 64px; letter-spacing: -0.015em; line-height: 1.02; text-shadow: 0 4px 22px rgba(0,0,0,.6); }}
.x i {{ position: absolute; left: -6px; right: -6px; top: 52%; height: 9px; background: #ff3b3b; border-radius: 5px; transform-origin: left center; transform: scaleX(0); }}
/* palabra gigante detrás de Antonio (solo en la capa «detras») */
.dt {{ position: absolute; z-index: 4; left: 70px; top: 420px; white-space: nowrap; font-weight: 900; font-size: 300px; letter-spacing: -0.05em; line-height: .85; color: var(--y); opacity: 0;
  text-shadow: 0 10px 50px rgba(0,0,0,.35); }}
.dt span {{ display: inline-block; opacity: 0; margin-right: .18em; }}
.dt span:last-child {{ margin-right: 0; }}
.ins {{ position: absolute; inset: 0; z-index: 6; background: radial-gradient(1500px 1000px at 50% 45%, #1d1257 0%, #0d0828 55%, #05030c 100%); overflow: hidden; }}
.ins .grain {{ position: absolute; inset: 0; background: radial-gradient(900px 600px at 70% 30%, rgba(91,60,255,.22), transparent 70%); }}
.big {{ font-weight: 900; color: var(--y); letter-spacing: -0.04em; line-height: .9; text-shadow: 0 0 60px rgba(255,210,63,.3); font-variant-numeric: tabular-nums; }}
.lab {{ font-weight: 800; letter-spacing: 0.02em; color: #fff; }}
.sq {{ position: absolute; width: 22px; height: 22px; border-radius: 5px; background: var(--y); opacity: 0; box-shadow: 0 0 12px rgba(255,210,63,.35); }}
.dot {{ position: absolute; width: 40px; height: 40px; border-radius: 50%; background: var(--y); opacity: 0; box-shadow: 0 0 16px rgba(255,210,63,.4); }}
#coin {{ position: absolute; z-index: 8; left: 110px; top: 630px; width: 230px; height: 230px; border-radius: 50%; opacity: 0;
  background: radial-gradient(circle at 35% 30%, #fff3b8 0%, #ffd23f 35%, #c99512 75%, #8a6206 100%);
  box-shadow: inset 0 0 0 12px rgba(138,98,6,.55), 0 20px 50px rgba(0,0,0,.55); display: flex; align-items: center; justify-content: center;
  font-weight: 900; font-size: 104px; color: #6b4a00; letter-spacing: -0.04em; }}
#lt {{ position: absolute; z-index: 5; left: 90px; top: 905px; opacity: 0; display: flex; align-items: stretch; gap: 22px; }}
#lt .bar {{ width: 8px; background: var(--y); border-radius: 4px; transform-origin: top; }}
#lt .nm {{ font-weight: 900; font-size: 52px; letter-spacing: -0.02em; line-height: 1; text-shadow: 0 4px 20px rgba(0,0,0,.6); }}
#lt .rol {{ font-weight: 700; font-size: 26px; letter-spacing: 0.12em; color: rgba(255,255,255,.85); margin-top: 10px; text-shadow: 0 3px 12px rgba(0,0,0,.6); }}
#todo {{ position: absolute; z-index: 5; left: 50%; top: 58%; width: 520px; margin-left: -260px; padding: 30px 36px; border-radius: 26px; opacity: 0;
  background: rgba(250,248,240,.97); color: #1a1530; box-shadow: 0 30px 70px rgba(0,0,0,.55); }}
#todo h4 {{ font-weight: 900; font-size: 34px; letter-spacing: 0.06em; margin-bottom: 14px; }}
#todo .it {{ display: flex; align-items: center; gap: 18px; font-weight: 700; font-size: 32px; padding: 9px 0; color: #3a3550; }}
#todo .bx {{ width: 34px; height: 34px; border: 4px solid #3a3550; border-radius: 8px; flex: none; }}
#todo .xx {{ position: absolute; inset: 0; border-radius: 26px; border: 8px solid #ff3b3b; opacity: 0; }}
#intro {{ position: absolute; inset: 0; z-index: 8; background: radial-gradient(1500px 1000px at 50% 45%, #1d1257 0%, #0d0828 55%, #05030c 100%); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px; }}
#intro .q {{ font-weight: 800; font-size: 74px; letter-spacing: -0.02em; display: flex; gap: .26em; }}
#intro .q span, #intro .r span {{ display: inline-block; opacity: 0; }}
#intro .r {{ font-weight: 900; font-size: 170px; letter-spacing: -0.045em; color: var(--y); line-height: .95; display: flex; gap: .22em; text-shadow: 0 0 60px rgba(255,210,63,.3); }}
#end {{ position: absolute; inset: 0; z-index: 8; background: #000; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px; opacity: 0; }}
#end .ep {{ font-weight: 800; font-size: 28px; letter-spacing: 0.4em; color: var(--y); opacity: 0; }}
#end .nm {{ font-weight: 900; font-size: 168px; letter-spacing: -0.04em; opacity: 0; }}
#end .sub {{ font-weight: 700; font-size: 40px; letter-spacing: 0.02em; color: rgba(255,255,255,.8); opacity: 0; }}
#black {{ position: absolute; inset: 0; z-index: 7; background: #000; opacity: 0; }}
/* capa «detras»: solo las palabras gigantes, fondo transparente */
.capa-detras, .capa-detras body {{ background: transparent !important; }}
.capa-detras #root > *:not(.dt):not(.det) {{ display: none !important; }}
.capa-todo .dt, .capa-todo .det {{ display: none !important; }}
"""

html, js = [], []

# ---------------- cámara ----------------
alt = 0
for i, c in enumerate(TL):
    t0, t1 = OFF + c["t"], OFF + c["t"] + c["dur"]
    ox, oy = origin(t0, t1)
    jump = c["tramo"] > 0
    s0 = (1.0 if alt % 2 == 0 else 1.08); alt += 1  # alternar encuadre: tapa los cortes de pausa
    grow = 0.12 if c["clip"] == 15 else 0.02   # el empuje principal ya lo hace el 2,5D de la base
    js.append(f'tl.set("#push", {{ transformOrigin: "{ox}px {oy}px", scale: {s0} }}, {T(t0)});')
    js.append(f'tl.set("#punch", {{ transformOrigin: "{ox}px {oy}px", scale: 1 }}, {T(t0)});')
    js.append(f'tl.to("#push", {{ scale: {s0 + grow:.3f}, duration: {T(c["dur"] - 0.02)}, ease: "none" }}, {T(t0)});')
for cid, key in PUNCH.items():
    tp = at(cid, key)
    near = faces(tp - 0.1, tp + 0.4)
    amt = 1.30 if near and sum(q["w"] < 0.08 for q in near) / len(near) > 0.5 else 1.13
    js.append(f'tl.to("#punch", {{ scale: {amt}, duration: 0.28, ease: "expo.out" }}, {T(tp - 0.03)});')
for cid, key in SHAKE.items():
    ts = at(cid, key)
    js.append(f'tl.to("#shake", {{ keyframes: {{ x: [0, -18, 15, -10, 6, 0], y: [0, 10, -8, 5, -2, 0] }}, duration: 0.34, ease: "none" }}, {T(ts)});')

# ---------------- transiciones ----------------
clip_starts = sorted({OFF + c["t"] for c in TL if c["tramo"] == 0})[1:]
special = set()
trans = sorted(set(clip_starts + [v[0] for v in INS.values()] + [v[1] for v in INS.values()]))
kinds = {}
n = 0
for t in trans:
    if any(abs(t - s) < 0.05 for s in special):
        continue
    if any(abs(t - u) < 0.4 for u in kinds):
        continue
    kinds[t] = "whip" if n % 2 else "flash"; n += 1
for t, k in kinds.items():
    if k == "flash":
        js.append(f'tl.to("#flash", {{ opacity: 0.85, duration: 0.09, ease: "power2.in" }}, {T(t - 0.09)});')
        js.append(f'tl.to("#flash", {{ opacity: 0, duration: 0.18, ease: "power2.out" }}, {T(t)});')
    else:
        js.append(f'tl.fromTo("#whip", {{ x: 220, filter: "blur(16px)" }}, {{ x: 0, filter: "blur(0px)", duration: 0.22, ease: "power3.out", immediateRender: false }}, {T(t)});')
        js.append(f'tl.to("#flash", {{ opacity: 0.35, duration: 0.06 }}, {T(t - 0.06)});')
        js.append(f'tl.to("#flash", {{ opacity: 0, duration: 0.14 }}, {T(t)});')

# ---------------- textos ----------------
for cid, lines in TEXTOS.items():
    a, b = span(cid)
    t_end = b
    for ia, ib in list(INS.values()) + [OVER["lapidas"]]:   # las lápidas ocupan el hueco del texto
        if a < ia < t_end:
            t_end = ia
    if cid == 11:   # en el plano general el texto pasa al bloque centrado tb11w
        t_end = min(t_end, next((OFF + x for x in PLANOS if OFF + x > at(11, "avion")), t_end))
    toks = [(k, txt, st) for ln in lines for k, txt, st in ln]
    first = min(at(cid, k) for k, _, st in toks if not st.startswith("D"))
    wf = wide_frac(first, t_end)
    has_dt = any(st.startswith("D") for _, _, st in toks)
    md = "T" if has_dt else ("C" if wf > 0.9 else ("B" if wf > 0.15 else "L"))
    bid = f"tb{cid}"
    lim = 700 if md == "L" else 760
    if md in ("L", "T"):
        fs_ = faces(first, t_end)
        if fs_:
            lim = int(min(lim, min(q["x"] for q in fs_) * W - 90 - 60))
    rows, dspans, dfirst = [], [], 1e9
    for li, ln in enumerate(lines):
        cells = []
        for ti, (k, txt, st) in enumerate(ln):
            tid = f"{bid}_{li}_{ti}"
            tt = at(cid, k)
            if st.startswith("D"):
                did, sid = f"dt{cid}", f"dt{cid}_{ti}"
                dspans.append(f'<span id="{sid}">{"0" if st == "Dk" else txt}</span>')
                dfirst = min(dfirst, tt)
                js.append(f'tl.fromTo("#{sid}", {{ opacity: 0, y: 60, scale: 1.12, filter: "blur(14px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.26, ease: "power3.out" }}, {T(tt - 0.05)});')
                if st == "Dk":
                    js.append(f'tl.to(cnt["{sid}"] = cnt["{sid}"] || {{ v: 0 }}, {{ v: {txt}, duration: 0.55, ease: "power2.out", onUpdate: () => {{ document.getElementById("{sid}").textContent = Math.round(cnt["{sid}"].v); }} }}, {T(tt - 0.05)});')
                continue
            cls = {"k": "a", "x": "x"}.get(st, st)
            inner = f'{txt}<i id="{tid}s"></i>' if st == "x" else txt
            cells.append(f'<span id="{tid}" class="tk {cls}">{inner}</span>')
            if st == "a":
                js.append(f'tl.fromTo("#{tid}", {{ opacity: 0, y: 34, scale: 1.18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.2, ease: "power3.out" }}, {T(tt - 0.05)});')
            elif st == "e":
                js.append(f'tl.fromTo("#{tid}", {{ opacity: 0, rotation: -25, scale: 0.4 }}, {{ opacity: 1, rotation: 0, scale: 1, duration: 0.35, ease: "back.out(2.2)" }}, {T(tt + 0.05)});')
            else:
                js.append(f'tl.fromTo("#{tid}", {{ opacity: 0, y: 22, filter: "blur(8px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.18, ease: "power3.out" }}, {T(tt - 0.04)});')
            if st == "x":
                kx, dx = TACHAR[cid]
                ts_ = at(cid, kx) + dx
                js.append(f'tl.to("#{tid}s", {{ scaleX: 1, duration: 0.22, ease: "power2.inOut" }}, {T(ts_)});')
                js.append(f'tl.to("#{tid}", {{ opacity: 0.45, duration: 0.2 }}, {T(ts_ + 0.1)});')
        if cells:
            rows.append(f'<div class="ln">{"".join(cells)}</div>')
    style = f' style="width:{lim}px" data-max="{lim}"' if md in ("L", "T") else ""
    html.append(f'<div id="{bid}" class="tb {md}"{style}>{"".join(rows)}</div>')
    if dspans:
        html.append(f'<div id="dt{cid}" class="dt" data-w="{DW.get(cid, 1100)}">{" ".join(dspans)}</div>')
        js.append(f'tl.set("#dt{cid}", {{ opacity: 1 }}, {T(dfirst - 0.06)});')
        js.append(f'tl.set("#dt{cid}", {{ opacity: 0 }}, {T(t_end)});')
    js.append(f'tl.set("#{bid}", {{ opacity: 1 }}, {T(first - 0.06)});')
    js.append(f'tl.set("#{bid}", {{ opacity: 0 }}, {T(t_end)});')

# ---------------- rótulo de apertura: la pregunta que hace de hilo ----------------
if OFF > 0:
    qw = ["¿QUÉ", "SE", "APRENDE", "DANDO"]
    html.append('<div id="intro" class="clip" data-start="0" data-duration="%s" data-track-index="3"><div class="q">%s</div><div class="r"><span>3.600</span><span>CHARLAS?</span></div></div>'
                % (T(OFF), "".join(f"<span>{w}</span>" for w in qw)))
    js.append('tl.fromTo("#intro .q span", { opacity: 0, y: 26, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.16, ease: "power3.out", stagger: 0.12 }, 0.12);')
    js.append('tl.fromTo("#intro .r span", { opacity: 0, scale: 1.3, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.24, ease: "power4.out", stagger: 0.14 }, 0.82);')
    js.append(f'tl.to("#intro", {{ scale: 1.12, duration: {T(OFF)}, ease: "none" }}, 0);')
    kinds_extra = OFF  # destello de salida del rótulo
    js.append(f'tl.to("#flash", {{ opacity: 0.85, duration: 0.09, ease: "power2.in" }}, {T(OFF - 0.09)});')
    js.append(f'tl.to("#flash", {{ opacity: 0, duration: 0.18, ease: "power2.out" }}, {T(OFF)});')

# ---------------- rótulo de Antonio (fragmento 2) ----------------
a2, b2 = span(2)
html.append('<div id="lt"><div class="bar"></div><div><div class="nm">ANTONIO MOAR</div><div class="rol">INGENIERO · DOCTOR EN EMPRENDIMIENTO · 57 TÍTULOS</div></div></div>')
js.append(f'tl.set("#lt", {{ opacity: 1 }}, {T(a2 + 0.1)});')
js.append(f'tl.fromTo("#lt .bar", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.3, ease: "power3.out" }}, {T(a2 + 0.1)});')
js.append(f'tl.fromTo("#lt .nm", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {T(a2 + 0.18)});')
js.append(f'tl.fromTo("#lt .rol", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {T(a2 + 0.3)});')
js.append(f'tl.to("#lt", {{ opacity: 0, duration: 0.12 }}, {T(b2 - 0.42)});')

# ---------------- animación 3D (Three.js): auditorio de 3.600 butacas que se encienden con el contador ----------------
a, b = INS["conf"]
t36 = at(1, "3")
T0C, DC = a + 0.05, max(0.6, b - a - 0.35)   # el contador y la ola de butacas comparten arranque, duración y curva
html.append(f'<section id="ins_conf" class="clip ins" data-start="{T(a)}" data-duration="{T(b - a)}" data-track-index="2">'
            '<canvas id="aud" width="1920" height="1080" style="position:absolute;inset:0;width:100%;height:100%"></canvas>'
            '<div style="position:absolute;left:0;right:0;top:70px;text-align:center"><div id="conf_n" class="big" style="font-size:210px;text-shadow:0 8px 40px rgba(0,0,0,.6),0 0 60px rgba(255,210,63,.3)">0</div>'
            '<div id="conf_l" class="lab" style="font-size:64px;margin-top:6px;opacity:0;letter-spacing:.06em;text-shadow:0 4px 24px rgba(0,0,0,.7)">CONFERENCIAS</div></div></section>')
fmt = 'const n = Math.round(cnt.conf.v); document.getElementById("conf_n").textContent = n >= 1000 ? Math.floor(n / 1000) + "." + String(n % 1000).padStart(3, "0") : n;'
js.append(f'tl.to(cnt.conf, {{ v: 3600, duration: {T(DC)}, ease: "power2.out", onUpdate: () => {{ {fmt} }} }}, {T(T0C)});')
js.append(f'tl.fromTo("#conf_l", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out", immediateRender: false }}, {T(at(1, "conferencias") - 0.05)});')
THREE_JS = f"""
<script type="module">
  import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.181.2/+esm";
  const A = {a:.3f}, B = {b:.3f}, T0 = {T0C:.3f}, DUR = {DC:.3f};
  const canvas = document.getElementById("aud");
  const renderer = new THREE.WebGLRenderer({{ canvas, alpha: true, antialias: true }});
  renderer.setSize(1920, 1080, false); renderer.setPixelRatio(1);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  const scene = new THREE.Scene();
  scene.fog = new THREE.Fog(0x0d0828, 40, 140);
  const camera = new THREE.PerspectiveCamera(42, 1920 / 1080, 0.1, 300);
  scene.add(new THREE.HemisphereLight(0x8f7bff, 0x120a30, 1.4));
  const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(10, 30, -20); scene.add(key);
  // suelo
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({{ color: 0x150f35, roughness: 0.9 }}));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  // escenario con foco y una silueta con micro
  const stage = new THREE.Mesh(new THREE.CylinderGeometry(7, 7.4, 1.2, 64, 1, false, Math.PI, Math.PI),
                               new THREE.MeshStandardMaterial({{ color: 0x2a2160, roughness: 0.5 }}));
  stage.position.set(0, 0.6, 0); scene.add(stage);
  const yellow = new THREE.MeshStandardMaterial({{ color: 0xffd23f, emissive: 0xffd23f, emissiveIntensity: 0.9 }});
  const body = new THREE.Mesh(new THREE.CapsuleGeometry(0.42, 1.3, 6, 16), yellow); body.position.set(0, 2.2, 1.5); scene.add(body);
  const head = new THREE.Mesh(new THREE.SphereGeometry(0.34, 24, 16), yellow); head.position.set(0, 3.45, 1.5); scene.add(head);
  const cone = new THREE.Mesh(new THREE.ConeGeometry(3.2, 14, 48, 1, true),
    new THREE.MeshBasicMaterial({{ color: 0xfff1c2, transparent: true, opacity: 0.05, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending }}));
  cone.position.set(0, 8.2, 1.5); scene.add(cone);
  const spot = new THREE.PointLight(0xffe6a8, 40, 18); spot.position.set(0, 7, 1.5); scene.add(spot);
  // 3.600 butacas: 40 filas en arco; cada fila tiene tantas butacas como le caben (más atrás, más largas)
  const ROWS = 40, ARC = 2.1, N = 3600;
  const radii = Array.from({{ length: ROWS }}, (_, r) => 16 + r * 1.35);
  const sumR = radii.reduce((s, x) => s + x, 0);
  const counts = radii.map((R) => Math.round(N * R / sumR));
  counts[ROWS - 1] += N - counts.reduce((s, x) => s + x, 0);
  const seat = new THREE.BoxGeometry(0.62, 0.42, 0.55);
  const mat = new THREE.MeshStandardMaterial({{ roughness: 0.6, emissive: 0xffffff, emissiveIntensity: 0.0 }});
  const seats = new THREE.InstancedMesh(seat, mat, N);
  const dummy = new THREE.Object3D(), order = new Float32Array(N);
  let k = 0;
  radii.forEach((R, r) => {{
    const n = counts[r];
    for (let c = 0; c < n; c++) {{
      const u = n > 1 ? c / (n - 1) : 0.5, ang = (u - 0.5) * ARC;
      dummy.position.set(Math.sin(ang) * R, 0.25 + r * 0.32, Math.cos(ang) * R + 1.5);
      dummy.rotation.y = ang; dummy.updateMatrix(); seats.setMatrixAt(k, dummy.matrix);
      order[k] = r / ROWS + Math.abs(u - 0.5) * 0.25;  // la ola va de delante atrás y del centro a los lados
      k++;
    }}
  }});
  // número de butaca encendida por orden de ola, para que el contador y las butacas cuadren
  const rank = new Float32Array(N);
  Array.from(order.keys()).sort((i, j) => order[i] - order[j]).forEach((i, n) => {{ rank[i] = n; }});
  scene.add(seats);
  const OFF = new THREE.Color(0x231c48), ON = new THREE.Color(0xf2b81c), tmp = new THREE.Color();
  const ease = (x) => 1 - (1 - x) * (1 - x);
  const lerp = (a, b, x) => a + (b - a) * x;
  function renderAt(time) {{
    if (time < A - 0.05 || time > B + 0.05) return;
    const p = Math.min(1, Math.max(0, (time - T0) / DUR));
    const lit = ease(p) * N;
    for (let i = 0; i < N; i++) {{
      const d = lit - rank[i];                       // >0: encendida; transición de 120 butacas
      const x = Math.min(1, Math.max(0, d / 120));
      tmp.copy(OFF).lerp(ON, x); seats.setColorAt(i, tmp);
    }}
    seats.instanceColor.needsUpdate = true;
    mat.emissiveIntensity = 0.0;
    // cámara: baja desde arriba del escenario hasta detrás de la silueta, mirando al público
    const q = Math.min(1, Math.max(0, (time - A) / (B - A)));
    const e = q * q * (3 - 2 * q);
    camera.position.set(lerp(-18, 2.6, e), lerp(70, 7.5, e), lerp(-30, -7.5, e));
    camera.lookAt(0, lerp(0, 6, e), lerp(30, 34, e));
    renderer.render(scene, camera);
  }}
  // las butacas brillan: el color encendido también emite
  mat.onBeforeCompile = (sh) => {{
    sh.fragmentShader = sh.fragmentShader.replace("#include <emissivemap_fragment>",
      "#include <emissivemap_fragment>\\n totalEmissiveRadiance = vColor.rgb * max(0.0, vColor.r - 0.3) * 0.75;");
  }};
  mat.vertexColors = false;
  window.addEventListener("hf-seek", (ev) => renderAt(ev.detail.time));
  renderAt(window.__hfThreeTime || 0);
</script>
"""

# ---------------- en plano: lápidas 30 / 75 en perspectiva junto a Antonio ----------------
a, b = OVER["lapidas"]
t30, t75, tmuerto = at(6, "30"), at(6, "75"), at(6, "muerto")
def lapida(i, x, lab, num):
    return (f'<div id="lp{i}" class="lp" style="position:absolute;left:{x}px;top:470px;width:240px;opacity:0;transform-origin:50% 100%">'
            f'<div class="stone" style="height:330px;border-radius:120px 120px 12px 12px;background:linear-gradient(#4a4378,#241e45);'
            f'box-shadow:inset 0 0 0 8px rgba(255,255,255,.07),18px 30px 50px rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center">'
            f'<span class="big" style="font-size:150px">{num}</span></div>'
            f'<div class="lab" style="font-size:28px;text-align:center;margin-top:16px;letter-spacing:.08em;white-space:nowrap;text-shadow:0 3px 14px rgba(0,0,0,.7)">{lab}</div></div>')
html.append('<div id="lps" style="position:absolute;z-index:5;inset:0;perspective:1100px;pointer-events:none">'
            f'{lapida(0, 110, "MUERE A LOS", "30")}{lapida(1, 400, "LO ENTIERRAN A LOS", "75")}'
            '<div id="lp_m" class="big" style="position:absolute;left:100px;top:340px;font-size:52px;color:#ff5b5b;opacity:0;white-space:nowrap;text-shadow:0 6px 30px rgba(0,0,0,.6)">PERO YA SE HA MUERTO</div></div>')
for i_, tt in ((0, t30), (1, t75)):
    js.append(f'tl.fromTo("#lp{i_}", {{ opacity: 0, y: 260, rotationX: -75, rotationY: 22 }}, {{ opacity: 1, y: 0, rotationX: 0, rotationY: 22, duration: 0.45, ease: "back.out(1.5)", immediateRender: false }}, {T(tt - 0.32)});')
js.append(f'tl.to(".lp", {{ y: -10, duration: {T(max(0.3, tmuerto - t75))}, ease: "sine.inOut" }}, {T(t75 + 0.15)});')
js.append(f'tl.to("#lp0 .stone", {{ background: "linear-gradient(#7a2232,#2e0d16)", duration: 0.15 }}, {T(tmuerto - 0.05)});')
js.append(f'tl.fromTo("#lp_m", {{ opacity: 0, scale: 1.3, filter: "blur(12px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.22, ease: "power4.out", immediateRender: false }}, {T(at(6, "pero") - 0.05)});')
js.append(f'tl.to(".lp", {{ keyframes: {{ x: [0, -14, 11, -6, 3, 0] }}, duration: 0.32, ease: "none" }}, {T(tmuerto)});')
js.append(f'tl.to("#lps", {{ opacity: 0, duration: 0.08 }}, {T(b - 0.08)});')

# ---------------- barra de vida: 18 gastados / 82 por delante (sobre la imagen) ----------------
c8a, c8b = span(8)
t18, t82 = at(8, "18"), at(8, "82")
html.append('<div id="vida" style="position:absolute;z-index:5;left:260px;top:850px;width:1400px;opacity:0;perspective:900px">'
            '<div id="vd_in" style="transform-origin:50% 100%">'
            '<div style="display:flex;justify-content:space-between;margin-bottom:14px"><span id="vd_g" class="lab" style="font-size:40px;color:rgba(255,255,255,.75);opacity:0">18 GASTADOS</span>'
            '<span id="vd_d" class="lab" style="font-size:52px;color:#FFD23F;opacity:0">82 POR DELANTE</span></div>'
            '<div style="position:relative;height:46px;border-radius:23px;background:rgba(10,8,25,.65);overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.5)">'
            '<div id="vd_bg" style="position:absolute;left:0;top:0;bottom:0;width:18%;background:#8c88a3;transform-origin:left"></div>'
            '<div id="vd_by" style="position:absolute;left:18%;top:0;bottom:0;width:82%;background:#FFD23F;transform-origin:left;box-shadow:0 0 30px rgba(255,210,63,.5)"></div></div></div></div>')
js.append(f'tl.set("#vida", {{ opacity: 1 }}, {T(t18 - 0.2)});')
js.append(f'tl.fromTo("#vd_in", {{ opacity: 0, rotationX: 80, y: 40 }}, {{ opacity: 1, rotationX: 0, y: 0, duration: 0.4, ease: "back.out(1.4)", immediateRender: false }}, {T(t18 - 0.2)});')
js.append(f'tl.fromTo("#vd_bg", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.35, ease: "power2.out" }}, {T(t18)});')
js.append(f'tl.to("#vd_g", {{ opacity: 1, duration: 0.2 }}, {T(t18)});')
js.append(f'tl.fromTo("#vd_by", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.9, ease: "power2.out" }}, {T(t82 - 0.05)});')
js.append(f'tl.fromTo("#vd_d", {{ opacity: 0, scale: 1.25 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power3.out", immediateRender: false }}, {T(t82 - 0.05)});')
js.append(f'tl.to("#vida", {{ opacity: 0, duration: 0.08 }}, {T(c8b - 0.08)});')

# ---------------- en plano: diana alrededor de Antonio (anillos e impactos DETRÁS de él, mira delante) ----------------
a, b = OVER["diana"]
tdisp = at(10, "disparado")
tiros = [tdisp, tdisp + 0.13, tdisp + 0.24]
ox, oy = origin(*span(10))
rings = "".join(f'<circle class="dr" cx="{ox}" cy="{oy}" r="{r}" fill="none" stroke="{"#FFD23F" if k % 2 == 0 else "rgba(255,255,255,.45)"}" stroke-width="{9 if k % 2 == 0 else 5}"/>'
                for k, r in enumerate([240, 320, 400, 480]))
holes = "".join(f'<g id="dh{k}" opacity="0" transform="translate({x} {y})"><circle r="20" fill="#05030c"/><circle r="20" fill="none" stroke="#ff5b5b" stroke-width="4"/>'
                f'<path d="M -38 -10 L -21 -3 M 30 -26 L 16 -11 M 8 38 L 4 21 M -22 30 L -12 16" stroke="#fff" stroke-width="3" opacity=".75"/></g>'
                for k, (x, y) in enumerate([(ox - 360, oy - 120), (ox + 330, oy - 190), (ox + 400, oy + 140)]))
html.append(f'<div id="dn" class="det" style="position:absolute;inset:0;z-index:4;opacity:0"><svg width="{W}" height="{H}">'
            f'<g id="dn_rings">{rings}<circle id="dn_dash" cx="{ox}" cy="{oy}" r="560" fill="none" stroke="rgba(255,210,63,.5)" stroke-width="4" stroke-dasharray="14 22"/></g>{holes}</svg></div>')
ticks = "".join(f'<line x1="{ox + dx * 190}" y1="{oy + dy * 190}" x2="{ox + dx * 270}" y2="{oy + dy * 270}" stroke="#FFD23F" stroke-width="7" stroke-linecap="round"/>'
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
html.append(f'<div id="hud" style="position:absolute;inset:0;z-index:5;opacity:0"><svg width="{W}" height="{H}"><g id="hud_g">{ticks}'
            f'<circle cx="{ox}" cy="{oy}" r="230" fill="none" stroke="#FFD23F" stroke-width="3" stroke-dasharray="40 30" opacity=".8"/></g></svg></div>')
js.append(f'tl.set("#dn", {{ opacity: 1 }}, {T(a)});')
js.append(f'tl.fromTo("#dn_rings .dr", {{ scale: 1.6, opacity: 0, svgOrigin: "{ox} {oy}" }}, {{ scale: 1, opacity: 1, svgOrigin: "{ox} {oy}", duration: 0.4, ease: "power3.out", stagger: 0.07, immediateRender: false }}, {T(a)});')
js.append(f'tl.fromTo("#dn_dash", {{ rotation: 0, svgOrigin: "{ox} {oy}" }}, {{ rotation: 90, svgOrigin: "{ox} {oy}", duration: {T(b - a)}, ease: "none", immediateRender: false }}, {T(a)});')
js.append(f'tl.set("#hud", {{ opacity: 1 }}, {T(a + 0.1)});')
js.append(f'tl.fromTo("#hud_g", {{ scale: 1.7, rotation: 45, opacity: 0, svgOrigin: "{ox} {oy}" }}, {{ scale: 1, rotation: 0, opacity: 1, svgOrigin: "{ox} {oy}", duration: 0.5, ease: "expo.out", immediateRender: false }}, {T(a + 0.1)});')
js.append(f'tl.to("#hud line, #hud circle", {{ stroke: "#ff4040", duration: 0.08 }}, {T(tdisp - 0.05)});')
for k, t in enumerate(tiros):
    js.append(f'tl.set("#dh{k}", {{ opacity: 1 }}, {T(t)});')
    js.append(f'tl.fromTo("#dh{k}", {{ scale: 2.2, svgOrigin: "0 0" }}, {{ scale: 1, duration: 0.12, ease: "power4.out", immediateRender: false }}, {T(t)});')
js.append(f'tl.to("#dn, #hud", {{ opacity: 0, duration: 0.08 }}, {T(b - 0.08)});')

# ---------------- en plano: avión que cruza por DETRÁS de la cabeza de Antonio ----------------
a, b = OVER["avion"]
ax_, ay_ = origin(a, min(b, a + 1.0))
plane = ('<g fill="#FFD23F"><path d="M -230 0 Q -230 -26 -190 -26 L 190 -26 Q 250 -26 270 0 Q 250 26 190 26 L -190 26 Q -230 26 -230 0 Z"/>'
         '<path d="M -20 -20 L 60 -20 L -40 -190 L -95 -190 Z"/><path d="M -20 20 L 60 20 L -40 190 L -95 190 Z"/>'
         '<path d="M -200 -18 L -160 -18 L -200 -95 L -230 -95 Z"/></g><g fill="#1a1238">' + "".join(f'<circle cx="{x}" cy="-4" r="7"/>' for x in range(-150, 200, 40)) + '</g>')
fly = next((OFF + x for x in PLANOS if OFF + x > at(11, "avion")), b) - a   # el avión vive solo en el plano medio
html.append(f'<div id="av" class="det" style="position:absolute;inset:0;z-index:4;opacity:0"><svg width="{W}" height="{H}">'
            f'<path id="av_trail" d="M 2300 {ay_ - 150} ' + " ".join(f"Q {x - 90} {ay_ - 150 + (40 if (x // 180) % 2 else -40)} {x - 180} {ay_ - 150}" for x in range(2300, -400, -180)) +
            f'" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="5" stroke-dasharray="1" pathLength="1" stroke-dashoffset="1"/>'
            f'<g transform="translate(0 {ay_ - 150})"><g id="av_p"><g transform="scale(-0.62 0.62)">{plane}</g></g></g></svg></div>')
js.append(f'tl.set("#av", {{ opacity: 1 }}, {T(a)});')
js.append(f'tl.fromTo("#av_p", {{ x: 2300 }}, {{ x: -400, duration: {T(fly)}, ease: "none", immediateRender: false }}, {T(a)});')
js.append(f'tl.to("#av_p", {{ keyframes: {{ y: [0, -22, 16, -26, 12, -8, 0], rotation: [0, -4, 3, -5, 2, 0, 0] }}, duration: {T(fly)}, ease: "none" }}, {T(a)});')
js.append(f'tl.fromTo("#av_trail", {{ strokeDashoffset: 1 }}, {{ strokeDashoffset: 0, duration: {T(fly)}, ease: "none", immediateRender: false }}, {T(a)});')
js.append(f'tl.set("#av", {{ opacity: 0 }}, {T(a + fly)});')

# ---------------- fragmento 11, plano general: «se estrella por turbulencias» centrado sobre la mesa ----------------
c11a_, c11b_ = span(11)
t_wide = next((OFF + x for x in PLANOS if OFF + x > at(11, "avion")), at(11, "estrellado"))
html.append('<div id="tb11w" class="tb B" style="opacity:1"><div class="ln"><span id="tb11w_0" class="tk n">SE ESTRELLA POR</span></div>'
            '<div class="ln"><span id="tb11w_1" class="tk a">TURBULENCIAS</span></div></div>')
js.append(f'tl.set("#tb11w", {{ opacity: 0 }}, 0);')
js.append(f'tl.set("#tb11w", {{ opacity: 1 }}, {T(t_wide)});')
js.append(f'tl.fromTo("#tb11w_0", {{ opacity: 0, y: 22, filter: "blur(8px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.18, ease: "power3.out" }}, {T(max(t_wide, at(11, "estrellado") - 0.04))});')
js.append(f'tl.fromTo("#tb11w_1", {{ opacity: 0, y: 34, scale: 1.18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.2, ease: "power3.out" }}, {T(at(11, "turbulencias") - 0.05)});')
js.append(f'tl.set("#tb11w", {{ opacity: 0 }}, {T(c11b_)});')

# ---------------- en plano: carretera recta al 95 % que gira en el 5 % (en perspectiva, hueco libre) ----------------
a, b = OVER["curva"]
tarq = at(12, "arquitectura")
html.append('<div id="cv" style="position:absolute;z-index:5;left:80px;top:690px;width:640px;height:260px;perspective:1000px;opacity:0">'
            '<svg id="cv_s" width="640" height="260" style="transform-origin:50% 100%;transform:rotateX(18deg) rotateY(-14deg)">'
            '<path id="cv_r" d="M 20 220 L 440 220" fill="none" stroke="rgba(255,255,255,.7)" stroke-width="22" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
            '<path id="cv_c" d="M 440 220 Q 610 220 620 30" fill="none" stroke="#FFD23F" stroke-width="26" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
            '<div id="cv_95" class="lab" style="position:absolute;left:20px;top:150px;font-size:26px;color:rgba(255,255,255,.8);opacity:0;letter-spacing:.1em">95 % RECTO</div></div>')
js.append(f'tl.set("#cv", {{ opacity: 1 }}, {T(a)});')
js.append(f'tl.to("#cv_r", {{ strokeDashoffset: 0, duration: 0.55, ease: "power2.inOut" }}, {T(a + 0.05)});')
js.append(f'tl.to("#cv_95", {{ opacity: 1, duration: 0.2 }}, {T(a + 0.35)});')
js.append(f'tl.to("#cv_c", {{ strokeDashoffset: 0, duration: 0.45, ease: "power2.out" }}, {T(tarq - 0.25)});')
js.append(f'tl.to("#cv", {{ opacity: 0, duration: 0.08 }}, {T(b - 0.08)});')

# ---------------- cierre ----------------
html.append('<div id="black"></div>')
js.append(f'tl.set("#black", {{ opacity: 1 }}, {T(VOZ_END)});')
html.append('<div id="end"><div class="ep">EPISODIO 08</div><div class="nm">ANTONIO MOAR</div><div class="sub">3.600 conferencias después</div></div>')
te0 = VOZ_END + SILENCIO
js.append(f'tl.set("#end", {{ opacity: 1 }}, {T(te0)});')
js.append(f'tl.fromTo("#end .nm", {{ opacity: 0, scale: 1.25, filter: "blur(16px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.7, ease: "expo.out", immediateRender: false }}, {T(te0)});')
js.append(f'tl.fromTo("#end .ep", {{ opacity: 0, y: -16 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out", immediateRender: false }}, {T(te0 + 0.25)});')
js.append(f'tl.fromTo("#end .sub", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out", immediateRender: false }}, {T(te0 + 0.45)});')
js.append(f'tl.to("#end", {{ opacity: 0, duration: 0.5 }}, {T(D - 0.55)});')

page = f"""<!doctype html>
<html lang="es" data-composition-variables='[{{"id":"capa","type":"enum","label":"Capa","default":"todo","options":[{{"value":"todo","label":"Todo"}},{{"value":"detras","label":"Solo palabras detrás"}}]}}]'>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Intro podcast Antonio Moar</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>{css}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-width="{W}" data-height="{H}" data-duration="{D}">
      <div id="push"><div id="punch"><div id="whip"><div id="shake">
        <video id="base" class="clip" src="assets/base_v5.mp4" muted playsinline data-start="{OFF}" data-duration="{VOZ_LEN}" data-track-index="0"></video>
      </div></div></div></div>
      <div id="vig"></div>
      {chr(10).join(html)}
      <div id="flash"></div>
    </div>
    <script>
      const capa = (window.__hyperframes && window.__hyperframes.getVariables ? window.__hyperframes.getVariables().capa : "todo") || "todo";
      document.documentElement.classList.add("capa-" + capa);
      const cnt = {{ conf: {{ v: 0 }}, cv: {{ v: 0 }}, av: {{ v: 0 }} }};
      const fit = () => {{
        document.querySelectorAll(".tb").forEach((b) => {{
          const max = b.dataset.max ? parseFloat(b.dataset.max) : 860;
          b.querySelectorAll(".ln").forEach((ln) => {{
            const w = ln.scrollWidth;
            if (w > max) ln.querySelectorAll(".tk").forEach((t) => {{ t.style.fontSize = (parseFloat(getComputedStyle(t).fontSize) * max / w).toFixed(1) + "px"; }});
          }});
        }});
        document.querySelectorAll(".dt").forEach((d) => {{
          const max = parseFloat(d.dataset.w || "1100");
          const w = d.scrollWidth;
          if (w > max) d.style.fontSize = (300 * max / w).toFixed(1) + "px";
        }});
      }};
      const build = () => {{
        fit();
        const tl = gsap.timeline({{ paused: true }});
        {chr(10).join("        " + l for l in js).strip()}
        window.__timelines["main"] = tl;
      }};
      document.fonts.ready.then(build);
    </script>
{THREE_JS}
  </body>
</html>
"""
open(os.path.join(P, "index.html"), "w").write(page)

dts = sorted((at(cid, k), cid) for cid, lines in TEXTOS.items() for ln in lines for k, _, st in ln if st.startswith("D"))
ev = {
    "off": OFF, "voz_end": VOZ_END, "duracion": D, "tarjeta": te0,
    "cortes": [OFF + c["t"] for c in TL[1:]],
    "saltos": [OFF + c["t"] for c in TL if c["tramo"] > 0],
    "trans": {T(k): v for k, v in kinds.items()},
    "ins": INS,
    "golpes": {**({"titulo": 0.84} if OFF > 0 else {}), "3600": t36, "descansas": at(13, "descansas"), "muerto": tmuerto, "disparado": tdisp,
               "5": at(12, "5"), "quiero": at(14, "quiero")},
    "huecos_musica": [at(6, "muere"), at(14, "quiero")],
    "tic_conf": INS["conf"][0] + 0.05, "tic_curva": at(12, "5"), "diana": OVER["diana"][0], "lapidas_in": [t30 - 0.32, t75 - 0.32], "tiros": tiros, "lapidas": [t30, t75],
    "barra": [t18, t82], "tachados": [at(14, "quiero") - 0.05], "avion": OVER["avion"][0],
    "detras": dts,
}
json.dump(ev, open(os.path.join(P, "render", "eventos_v4.json"), "w"), indent=1)
print("D =", D, "· voz hasta", VOZ_END, "· palabras detrás:", [(round(t, 2), c) for t, c in dts])
