"""Producción 24/12/2026 (3 reels: ciudad 10:00 + 2 apuestas).
6201 (17:30) HERMANO de la CALCULADORA DEL ANIVERSARIO (22/12: 2.342 vistas, 16 envíos, 9,2/1k a 36 h → regla 'hermano en 48 h'). Cambia UNA cosa: el resultado es el
  NÚMERO DE PIE de otra persona, sin que se entere (para regalar por Reyes). ((pie·50 + 1013)·2) − año = 100·pie + (2026 − año): los 2 últimos = años que cumple en 2026, los 2 primeros = pie.
6202 (13:00) ADAPTA DEL RADAR 'What languages do you speak?' (instagram.com/reel/DgMvJmnTlip/, 720K vistas según Chatfuel 22/12): lista de 'idiomas' inventados con nivel.
  Versión propia: idioma MADRE, nivel nativo, con traducciones. Texto, dibujo y ejemplos propios; sin su audio (licencia).
MOTOR v65: `BRIDGE` en ciudad.js (puente a medias), `lang_row()` y `translate_card()`."""
import math, sys, random
import skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad
from dia_20261217 import pop
from dia_20261218 import bar, vortex
from dia_20261220 import rays, confetti, calc, KEYS
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PINK = 0xFFFF7AB8
RR = lambda x, y, w, h, r: skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
def spoken(P, t): s = K.seg_at(P, t); return s["speech"][1] - s["a"]

# ============================ 6201 EL NÚMERO DE PIE
for pie in range(16, 51):
    for a in range(1927, 2027): assert divmod((pie * 50 + 1013) * 2 - a, 100) == (pie, 2026 - a)
assert [42 * 50, 2100 + 1013, 3113 * 2, 6226 - 1990] == [2100, 3113, 6226, 4236]
STEPS = {"s2": ("42×50=", 2100, "SU PIE × 50", "0"), "s3": ("+1013=", 3113, "+ 1013", "2100"), "s4": ("×2=", 6226, "× 2", "3113"), "s5": ("−1990=", 4236, "− AÑO EN QUE NACIÓ", "6226")}
T0, PER = .35, .25


def bubble(c, x, y, w, h, txt, size, col=WHITE, fg=INK, tail=-1, k=1.0):
    if not pop(c, x, y, k): return
    p = skia.Path(); p.moveTo(tail * w * .25 - 40, h / 2 - 10); p.lineTo(tail * w * .38, h / 2 + 80); p.lineTo(tail * w * .25 + 50, h / 2 - 10); p.close()
    c.drawPath(p, fill(col)); rect(c, -w / 2, -h / 2, w, h, col, 60)
    ls = txt.split("|")
    for i, l in enumerate(ls): draw_text(c, l, 0, (i - (len(ls) - 1) / 2) * size * 1.12 + size * .35, size, fg, shadow=False)
    c.restore()


def s_pie(c, t, P, V):
    sid, lt, d = seg(P, t); vgrad(c, 0xFF0E5A6E, 0xFF03141E); vortex(c, t, CYAN)
    if sid == "h":
        K.glow(c, W / 2, 1200, 560, GOLD, .5)
        K.emoji(c, "👟", W / 2, 1180 + 16 * math.sin(t * 5), 560, rot=-8 + 5 * math.sin(t * 4))
        n = [42, 38, 44, 40, 36, 43][int(t * 6) % 6]
        c.save(); c.translate(W / 2 + 250, 900); c.rotate(10 + 4 * math.sin(t * 5)); rect(c, -150, -110, 300, 220, WHITE, 40); c.drawRRect(RR(-150, -110, 300, 220, 40), stroke(GOLD, 12)); draw_text(c, f"¿{n}?", 0, 42, 120, INK, shadow=False); c.restore()
        K.emoji(c, "🎁", 210, 1560 + 14 * math.sin(t * 4 + 1), 230, rot=8 * math.sin(t * 3)); K.emoji(c, "🤫", 860, 1560 + 14 * math.sin(t * 4), 230); bar(c, "SIN QUE SE ENTERE", 1420, 92, RED, WHITE, 1.0); return
    if sid == "s1":
        K.emoji(c, "😇", 300, 1500 + 10 * math.sin(t * 5), 380); bubble(c, W / 2 + 40, 1060, 860, 330, "TE ADIVINO|LA EDAD", 130, k=clamp(lt / .25 + .3))
        K.emoji(c, "📱", 800, 1500 + 12 * math.sin(t * 4 + 2), 300, rot=10 * math.sin(t * 6)); return
    if sid in STEPS:
        seq, res, big, prevv = STEPS[sid]; sp = spoken(P, t)
        if pop(c, W / 2, 840, .35 + lt / .3): s = 1 + .03 * math.sin(t * 7); c.scale(s, s); rect(c, -470, -115, 940, 210, GOLD, 50); draw_text(c, big, 0, 42, 130 if len(big) < 14 else 84, INK, shadow=False); c.restore()
        j = int((lt - T0) / PER) if lt >= T0 else -1; hk = 0; hot = None; disp = prevv
        if j >= 0:
            jj = min(j, len(seq) - 1); hot = seq[jj]; hk = clamp(1 - (lt - T0 - jj * PER) / .22); body = seq[:jj + 1]; disp = str(res) if body.endswith("=") else ((prevv if sid != "s2" else "") + body)
        calc(c, W / 2, 1370, .82, t, disp, hot, hk)
        draw_text(c, "EJEMPLO: PIE 42, NACIÓ EN 1990", W / 2, 1822, 44, WHITE, outline=8)
        left = clamp((d - lt) / max(.1, d - sp)) if lt > sp else 1; rect(c, 190, 1850, 700, 26, 0x44FFFFFF, 13); rect(c, 190, 1850, 700 * left, 26, CYAN if left > .3 else RED, 13); return
    if sid == "s6":
        rays(c, t, 1180, GOLD, .2); K.glow(c, W / 2, 1180, 620, GOLD, .5)
        a, b = P["tl"]["s6"]; k2 = clamp((lt - (d * .42)) / .3); sp1 = ease_io(clamp(lt / .4))
        for txt, x, l1, l2, col, k in (("42", W / 2 - 60 - 175 * sp1, "SU PIE", "👟", GOLD, k2), ("36", W / 2 + 60 + 175 * sp1, "SU EDAD", "🎂", CYAN, 1)):
            z = 1 + (.12 * math.sin(t * 9) if (txt == "42" and k2 > 0 and k2 >= 1) else 0) * .5
            c.save(); c.translate(x, 1130); c.scale(z, z); rect(c, -215, -230, 430, 460, 0xFF07202C, 50); c.drawRRect(RR(-215, -230, 430, 460, 50), stroke(with_alpha(col, .25 + .75 * k), 14))
            draw_text(c, txt, 0, 50, 260, WHITE, shadow=False)
            if k > 0: draw_text(c, l1, 0, 175, 80, with_alpha(col, k), shadow=False)
            c.restore()
            if k > 0: K.emoji(c, l2, x, 1500 - 18 * abs(math.sin(t * 5)), 240 * K.ease_back(k), rot=6 * math.sin(t * 4))
        if k2 > 0: confetti(c, lt - d * .42, 5, 60, 1200)
        bar(c, "LO QUE QUERÍAS SABER 🤫".replace(" 🤫", ""), 1740, 62, GOLD, INK, k2); return
    for i, e in enumerate("🎁👟🎁"): K.emoji(c, e, 220 + i * 320, 900 + 28 * abs(math.sin(t * 5 + i)), 250, rot=10 * math.sin(t * 4 + i))
    bubble(c, W / 2, 1240, 860, 260, "«TE ADIVINO LA EDAD»", 66, k=clamp((lt - .3) / .3))


V6201 = dict(slug="6201_numero_de_pie_calculadora", accent=GOLD, drone=0.02, scene=s_pie, mood="misterio", music=0.05, voices=K.VOICES, send="A QUIEN NO SABE QUÉ REGALAR", follow=False, rehook=None,
             sfx=[(s, T0 + PER * i, "click", .28) for s, v in STEPS.items() for i in range(len(v[0]))] + [("s6", 1.6, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Vas a regalar zapatillas? Averigua su número sin que se entere.", cap="¿Qué *NÚMERO* calza?", hold=.05),
    dict(id="s1", who="nar", cut=True, say="Dile que le adivinas la edad con la calculadora.", cap="Tú dile *ESTO*", hold=.2),
    dict(id="s2", who="nar", cut=True, say="Que ponga su número de pie, por cincuenta.", cap="Su *PIE* por 50", hold=.35),
    dict(id="s3", who="nar", cut=True, say="Al resultado, que le sume mil trece.", cap="Más *1013*", hold=.2),
    dict(id="s4", who="nar", cut=True, say="Que lo multiplique por dos.", cap="Por *2*", hold=.35),
    dict(id="s5", who="nar", cut=True, say="Y que reste su año de nacimiento.", cap="Menos su *AÑO*", hold=.5),
    dict(id="s6", who="nar", cut=True, say="Las dos últimas cifras, su edad. Las dos primeras, el número que calza.", cap="¡Le tienes *EL PIE*!", hold=.5),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien todavía no sabe qué regalar.", cap="¿Quién no sabe | *QUÉ REGALAR*?", hold=.2),
])

# ============================ 6202 ¿QUÉ IDIOMAS HABLAS? MADRE, NIVEL NATIVO
def lang_row(c, y, name, lvl, pct, col, k, hot=0.0, t=0.0):
    """v65: fila de 'idioma' con barra de nivel."""
    c.save(); c.translate(W / 2, y); s = 1 + .025 * hot * math.sin(t * 8); c.scale(s, s)
    if hot: K.glow(c, 0, 0, 520, GOLD, .45)
    rect(c, -450, -120, 900, 240, 0xFF1B2140 if not hot else 0xFF3A2A08, 44)
    if hot: c.drawRRect(RR(-450, -120, 900, 240, 44), stroke(GOLD, 10))
    draw_text(c, name, -400, -10, 92, WHITE if not hot else GOLD, align="left", shadow=False); draw_text(c, lvl, 400, -14, 54, col, align="right", shadow=False)
    rect(c, -400, 40, 800, 36, 0x44FFFFFF, 18); rect(c, -400, 40, max(36, 800 * pct * k), 36, col, 18); c.restore()


TR = {"s1": ("HAZ LO|QUE QUIERAS", "NI SE TE|OCURRA", "👩"), "s2": ("NO HACE FALTA|QUE TRAIGAS NADA", "TRAE EL|POSTRE", "👩"), "s3": ("DEJA, YA LO|RECOJO YO", "LEVÁNTATE.|AHORA.", "👩")}
CUT = {}


def translate_card(c, t, lt, d, a, b, emo, u):
    """v65: tarjeta de traductor: arriba la frase, abajo la traducción (cae a los u s)."""
    rect(c, 70, 760, 940, 470, WHITE, 60); rect(c, 70, 760, 940, 96, 0xFFFF7AB8, 48); rect(c, 70, 810, 940, 46, 0xFFFF7AB8, 0)
    draw_text(c, "MADRE", 120, 832, 62, INK, align="left", shadow=False); draw_text(c, "→ ESPAÑOL", 960, 830, 52, INK, align="right", shadow=False)
    K.emoji(c, emo, 200, 1040 + 8 * math.sin(t * 6), 200, rot=4 * math.sin(t * 5))
    for i, l in enumerate(a.split("|")):
        f = 72 if len(l) < 14 else 62; draw_text(c, l, 640, 1015 + i * 90, f, INK, shadow=False)
    y = 1470
    if lt < u:
        rect(c, 70, y - 200, 940, 400, 0xFF1B2140, 60)
        for i in range(3): c.drawCircle(W / 2 - 90 + i * 90, y + 22 * math.sin(t * 9 - i), 26, fill(GOLD))
        return
    k = clamp((lt - u) / .22); s = lerp(1.5, 1, ease_io(k)); sh = 10 * math.exp(-(lt - u) * 6) * math.sin(t * 60)
    c.save(); c.translate(W / 2 + sh, y); c.scale(s, s); c.rotate(-3 * k); K.glow(c, 0, 0, 560, RED, .5 * k); rect(c, -470, -200, 940, 400, RED, 60)
    for i, l in enumerate(b.split("|")): draw_text(c, l, 0, -28 + i * 150, 138, WHITE, shadow=False)
    c.restore()


def s_madre(c, t, P, V):
    sid, lt, d = seg(P, t); vgrad(c, 0xFF2A1466, 0xFF0A0420); rays(c, t, 1200, PINK, .05)
    if sid == "h":
        lang_row(c, 860, "INGLÉS", "REGULAR", .32, CYAN, 1); lang_row(c, 1130, "FRANCÉS", "«BONJOUR»", .08, CYAN, 1)
        lang_row(c, 1410, "MADRE", "NATIVO", 1.0, GOLD, .75 + .25 * math.sin(min(1, t) * math.pi / 2), 1.0, t)
        K.emoji(c, "👩", 260, 1690 + 14 * math.sin(t * 6), 230, rot=6 * math.sin(t * 5)); K.emoji(c, "🏅", 800, 1690 + 14 * math.sin(t * 6 + 2), 210); return
    if sid in TR:
        a, b, e = TR[sid]; translate_card(c, t, lt, d, a, b, e, V["_cut"][sid]); return
    K.emoji(c, "👩", 330, 900 + 14 * math.sin(t * 6), 300, rot=5 * math.sin(t * 5)); K.emoji(c, "🏅", 760, 900 + 14 * math.sin(t * 6 + 2), 260)
    lang_row(c, 1240, "MADRE", "NATIVO", 1.0, GOLD, 1, 1.0, t)


V6202 = dict(slug="6202_idioma_madre", accent=PINK, drone=0.0, scene=s_madre, mood="luz", music=0.06, voices=K.VOICES, send="A TU HERMANO: TAMBIÉN LO HABLA", follow=False, rehook=None,
             _cut=dict(s1=2.15, s2=2.45, s3=2.6), sfx=[("s1", 2.15, "bell", .12), ("s2", 2.45, "bell", .12), ("s3", 2.6, "bell", .12)], segs=[
    dict(id="h", who="nar", say="¿Qué idiomas hablas? Inglés, regular. Y madre, nivel nativo.", cap="¿Qué *IDIOMAS* hablas?", hold=.15),
    dict(id="s1", who="nar", cut=True, say="Haz lo que quieras. Traducción: ni se te ocurra.", cap="«Haz lo que *QUIERAS*»", hold=.35),
    dict(id="s2", who="nar", cut=True, say="No hace falta que traigas nada. Traducción: trae el postre.", cap="«No traigas *NADA*»", hold=.35),
    dict(id="s3", who="nar", cut=True, say="Deja, que ya lo recojo yo. Traducción: levántate ahora mismo.", cap="«Ya lo recojo *YO*»", hold=.45),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu hermano, que también lo habla.", cap="Mándaselo a | *TU HERMANO*", hold=.2),
])
VIDEOS = {"6201": V6201, "6202": V6202}


def make_scene(k, V):
    def scene(c, t, P):
        V["scene"](c, t, P, V); sid, lt, d = seg(P, t)
        if k == "6201" and sid == "s6" and lt > .3: K.tag(c, W / 2, 1890 if sid == "s2" else 1850, "NÚMERO DE PIE SIN MEDIOS · EDAD: LA QUE CUMPLE EN 2026", lt - .3, accent=WHITE, size=26)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        import importlib.util
        for k, V in VIDEOS.items():
            vo = V["voices"]["nar"]; print(k, check_voice.check(V["segs"], speed=vo[1], voice=vo[0]), flush=True)
        sp = importlib.util.spec_from_file_location("g", "/home/claude/tiktok/real/ciudad_guion_6209_ciudad_448.py"); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
        vo = K.VOICES["nar"]; print("ciudad", check_voice.check(g.SEGS, speed=vo[1], voice=vo[0]))
        print("FALLBACK", getattr(K.voice, "FALLBACK_USED", None)); raise SystemExit
    if arg == "dur":
        for k, V in VIDEOS.items():
            P = K.plan(V); print(k, round(P["total"], 1), {kk: (round(v[0], 2), round(v[1], 2)) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    pv = None
    if len(sys.argv) > 2: pv = "auto" if sys.argv[2] == "p" else [float(x) for x in sys.argv[2].split(",")]
    for k in (list(VIDEOS) if arg == "all" else arg.split(",")):
        V = VIDEOS[k]; K.run(V, make_scene(k, V), OUT, preview=pv)
