"""v4 — composición final de imagen:
1. silueta de las personas en render/v4_todo.mp4 (Apple Vision, herramientas/silueta)
2. palabras gigantes (render/v4_detras.mov, con alfa) recortadas por la silueta → quedan DETRÁS de Antonio
3. grano fino de película en todo y aberración cromática solo en los golpes
Sale render/v4_video.mp4 (mudo). Uso: python -I post_v4.py
"""
import json, os, subprocess

P = os.path.dirname(os.path.abspath(__file__))
R = lambda *a: os.path.join(P, "render", *a)
SIL = os.path.expanduser("~/editor-de-video/herramientas/silueta")
ev = json.load(open(R("eventos_v4.json")))

mask = R("v4_mascara.mp4")
if not os.path.exists(mask) or os.path.getmtime(mask) < os.path.getmtime(R("v4_todo.mp4")):
    sil = subprocess.Popen([SIL, R("v4_todo.mp4"), "960", "540"], stdout=subprocess.PIPE)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "960x540", "-r", "24", "-i", "-",
                    "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", mask], stdin=sil.stdout, check=True)
    sil.wait()

hits = list(ev["golpes"].values())
ca = "+".join(f"between(t,{t - 0.02:.3f},{t + 0.16:.3f})" for t in hits)
fc = (
    "[2:v]scale=1920:1080:flags=bicubic,format=gray,gblur=sigma=1.4,negate[inv];"
    "[1:v]format=yuva444p,split[c][c2];[c2]alphaextract[al];"
    "[al][inv]blend=all_mode=multiply,format=gray[al2];"
    "[c]format=yuv444p[cc];[cc][al2]alphamerge[fg];"
    "[0:v][fg]overlay=format=auto:shortest=1[comp];"
    f"[comp]rgbashift=rh=-7:bh=7:enable='{ca}',noise=c0s=7:c0f=t,format=yuv420p[out]"
)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", R("v4_todo.mp4"), "-i", R("v4_detras.mov"), "-i", mask,
                "-filter_complex", fc, "-map", "[out]", "-r", "24", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                "-movflags", "+faststart", R("v4_video.mp4")], check=True, stdin=subprocess.DEVNULL)
print("ok", R("v4_video.mp4"))
