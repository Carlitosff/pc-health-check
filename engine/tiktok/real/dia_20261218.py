"""Producción 18/12/2026 — RETO 10.000, día 19 (viernes). Todo 2D salvo la ciudad. Voz: core.VOICES (supertonicR:5); Hugging Face sigue con 403.
LECTURA 17/12: las 2 pruebas en directo pasaron de 1.000 (refranes 1.275 a las 13:00, sonidos 1.446 a las 19:30) → 3 pruebas al día + 1 evento del cielo.
MEJORA DEL DÍA (motor v59): `music_box()` = caja de música sintetizada que toca melodías de dominio público y enciende campanas sincronizadas;
  `lineup()` = rueda de reconocimiento con bocadillos (acertijos de lógica); DREAM en la ciudad (apagón y vuelta ventana a ventana).
  5601 EXPLOTAR · CIELO + EMOCIÓN: la noche más larga. Artículo 14 (14/12/2026, cita al IGN), tiempo.com y salidapuestasol.com: lunes 21/12/2026 21:50
       peninsular; Madrid: puesta 17:51, salida 08:34–08:35, luz 9 h 17 min, noche 14 h 43 min; 1/2: +51 min de luz frente al solsticio.
  5602 EXPLORAR · ADIVINA EL VILLANCICO con 4 notas. Melodías de dominio público: Jingle Bells (Pierpont, 1857), Noche de paz (Gruber, 1818),
       We Wish You (tradicional inglesa), Adeste fideles (Wade, s. XVIII).
  5603 EXPLOTAR · MENTALISMO: 9n → suma de cifras 9 → −5 = 4 → D → Dinamarca (único país de Europa con D) → 5.ª letra M → mono.
  5604 EXPLORAR · ACERTIJO: ¿quién se ha comido el turrón? Solo uno dice la verdad (solución única por fuerza bruta)."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, spheres as S
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261208 import ring
from dia_20261211 import country_shape
from dia_20261215 import town
from dia_20261217 import pop
OUT = "/home/claude/tiktok/outdaily"; SR = K.SR
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; PINK = 0xFFFF7AB8
DAY = S.load("earth_atmos_2048.jpg"); NIGHT = S.load("earth_lights_2048.png")


def mix(a, b, k):
    return skia.ColorSetARGB(255, *[int(lerp((a >> s) & 255, (b >> s) & 255, clamp(k))) for s in (16, 8, 0)])


def bar(c, txt, y, size, col=0xF0101030, fg=WHITE, k=1.0, w=None):
    f = K.font(size, K.TF_XBOLD) if hasattr(K, "TF_XBOLD") else None
    ww = w or ((K.text_w(txt, f) if f else len(txt) * size * .6) + 90)
    if pop(c, W / 2, y, k):
        rect(c, -ww / 2, -size * .85, ww, size * 1.7, col, 36); draw_text(c, txt, 0, size * .34, size, fg, shadow=False); c.restore()


# ============================ 5601 LA NOCHE MÁS LARGA
def clock(c, x, y, r, hh, t, a=1.0):
    """reloj nocturno: hh en horas (0–24) sobre esfera de 12 h."""
    K.glow(c, x, y, r * 1.5, GOLD, .35 * a); c.drawCircle(x, y, r, fill(0xFF101A3C)); c.drawCircle(x, y, r, stroke(GOLD, 14))
    for i in range(12):
        an = i * math.pi / 6; c.drawLine(x + r * .80 * math.sin(an), y - r * .80 * math.cos(an), x + r * .9 * math.sin(an), y - r * .9 * math.cos(an), stroke(WHITE, 10 if i % 3 == 0 else 5))
    for an, l, w in ((hh * math.pi / 6, .5, 20), (hh * math.pi * 2, .74, 12)):
        c.drawLine(x, y, x + r * l * math.sin(an), y - r * l * math.cos(an), stroke(WHITE, w))
    c.drawCircle(x, y, 18, fill(GOLD))


def startrail(c, t, sp, a=1.0):
    q = random.Random(5)
    for i in range(120):
        r = q.uniform(60, 1250); an = q.uniform(0, 360) + t * sp; col = q.choice([0xFFFFFFFF, 0xFFBFD4FF, 0xFFFFE6B0]); c.drawArc(skia.Rect(W / 2 - r, 900 - r, W / 2 + r, 900 + r), an, 10 + sp * .5, False, stroke(with_alpha(col, a * q.uniform(.25, .9)), q.uniform(2, 4)))


def s_noche(c, t, P, V):
    sid, lt, d = seg(P, t)
    if sid == "h":
        vgrad(c, 0xFF0A1440, 0xFF1B1038); startrail(c, t, 14); hh = 17.85 + 14.72 * ((t * .45) % 1)
        clock(c, W / 2, 1120, 250, hh, t); town(c, t, 1640); 
        bar(c, "LUNES 21 DE DICIEMBRE" if lt < 2.3 else "14 H 43 MIN A OSCURAS", 1510, 66, GOLD, INK, 1 if lt < 2.3 else clamp((lt - 2.3) / .3 + .3)); return
    if sid == "s1":
        k = ease_io(clamp(lt / (d * .45))); dk = clamp((lt - d * .12) / (d * .3)); up = ease_io(clamp((lt - d * .72) / (d * .24)))
        n = dk * (1 - .75 * up)
        c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 1700)], [mix(0xFF3B5FA8, 0xFF060A20, n), mix(0xFFFF9A4A, 0xFF1A1440, n)]))); stars(c, t, 110, 9, 1300, n)
        sx, sy = 820, 1180 + 520 * k
        if k < 1: K.glow(c, sx, sy, 330, 0xFFFFB040, .9); c.drawCircle(sx, sy, 105, fill(0xFFFFE08A))
        if up > 0: K.glow(c, 260, 1700 - 420 * up, 330, 0xFFFFB040, .9 * up); c.drawCircle(260, 1700 - 420 * up, 105, fill(0xFFFFE08A))
        town(c, t, 1640, 0xFF0A0E1E)
        hh = 17.85 + 14.72 * ease_io(clamp((lt - d * .3) / (d * .55)))
        rect(c, 250, 800, 580, 190, 0xE6060A1C, 44); h24 = hh % 24; draw_text(c, f"{int(h24):02d}:{int(h24 % 1 * 60 + .5) % 60:02d}", W / 2, 940, 150, GOLD, shadow=False); return
    if sid == "s2":
        vgrad(c, 0xFF050818, 0xFF02030A); stars(c, t, 130, 4, H, .8); D = 820; tl = -.409 * ease_io(clamp(lt / .9))
        im = S.render(D, DAY, spin=lt * .3 - .5, tilt=tl, light=(-.95, 0, .30), night=NIGHT, lat0=0.0, gain=1.35); S.draw_planet(c, W / 2 + 40, 1190, 350, im); S.atmosphere(c, W / 2 + 40, 1190, 350, light=(-.95, 0))
        ax, ay = 450 * math.sin(-tl), 450 * math.cos(tl); c.drawLine(W / 2 + 40 + ax * .80, 1190 - ay * .80, W / 2 + 40 + ax, 1190 - ay, stroke(WHITE, 8)); c.drawLine(W / 2 + 40 - ax * .80, 1190 + ay * .80, W / 2 + 40 - ax, 1190 + ay, stroke(WHITE, 8))
        K.glow(c, -60, 1190, 420, 0xFFFFC860, .9)
        for i in range(5):
            q = (t * .8 + i / 5) % 1; y = 970 + i * 110; c.drawLine(20 + 120 * q, y, 80 + 120 * q, y, stroke(with_alpha(GOLD, 1 - q), 10))
        bar(c, "LUNES 21 · 21:50", 1690, 80, GOLD, INK, clamp((lt - d * .25) / .3)); return
    if sid == "s3":
        k = ease_io(clamp((lt - .3) / (d * .8))); vgrad(c, mix(0xFF060A20, 0xFF2E3F8A, k), mix(0xFF150F33, 0xFFB8562E, k)); stars(c, t, 90, 9, 1200, 1 - .7 * k)
        x = 540 - 300 * k  # frontera noche/luz que cede
        rect(c, 90, 960, 900, 250, 0xFF05070F, 60); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(90, 960, 900, 250), 60, 60), True)
        xx = 90 + 900 * (.613 - .10 * k) + 8 * math.sin(t * 9); rect(c, 90, 960, xx - 90, 250, 0xFF1A2560); rect(c, xx, 960, 1000, 250, GOLD); c.restore(); K.glow(c, xx, 1085, 170, GOLD, .7)
        K.emoji(c, "🌙", 90 + (xx - 90) / 2, 1085, 150 - 30 * k, rot=-10); K.emoji(c, "☀", (xx + 990) / 2, 1085, 140 + 40 * k, rot=t * 40)
        draw_text(c, "NOCHE", 240, 1290, 60, WHITE, outline=8); draw_text(c, "LUZ", 860, 1290, 60, GOLD, outline=8)
        for i in range(3):
            q = (t * 1.1 + i / 3) % 1; p = skia.Path(); ax = 560 - 190 * q; p.moveTo(ax + 40, 1390); p.lineTo(ax, 1440); p.lineTo(ax + 40, 1490); c.drawPath(p, stroke(with_alpha(GOLD, math.sin(math.pi * q)), 18))
        town(c, t, 1700, 0xFF0A0E1E); return
    if sid == "s4":
        k = clamp((lt - .25) / (d * .68)); day = int(42 * ease_io(k)); m = 51 * (day / 42) ** 1.9; vgrad(c, mix(0xFF1A2560, 0xFF4F8BD8, k), mix(0xFFB8562E, 0xFFFFD08A, k))
        K.glow(c, W / 2, 1650 - 500 * k, 480, 0xFFFFD060, .8); c.drawCircle(W / 2, 1650 - 500 * k, 150 + 40 * k, fill(0xFFFFE9A0)); town(c, t, 1700, 0xFF1A2036, 0)
        dd = 21 + day; lab = f"{dd} DIC" if dd <= 31 else (f"{dd - 31} ENE" if dd <= 62 else f"{dd - 62} FEB")
        rect(c, 340, 760, 400, 150, WHITE, 30); rect(c, 340, 760, 400, 40, RED, 20); draw_text(c, lab, W / 2, 885, 84, INK, shadow=False)
        draw_text(c, f"{int(round(m))} MIN MÁS", W / 2, 1190, 150 + 8 * math.sin(t * 8), WHITE, outline=16); draw_text(c, "DE LUZ QUE EL LUNES 21", W / 2, 1290, 62, WHITE, outline=10); return
    vgrad(c, 0xFF3A63B8, 0xFFFFB870); K.glow(c, W / 2, 940, 560, 0xFFFFE08A, .9)
    for i in range(16):
        an = i * math.pi / 8 + t * .3; c.drawLine(W / 2 + 190 * math.cos(an), 900 + 190 * math.sin(an), W / 2 + (260 + 20 * math.sin(t * 4 + i)) * math.cos(an), 900 + (260 + 20 * math.sin(t * 4 + i)) * math.sin(an), stroke(0xFFFFF1B8, 14))
    c.drawCircle(W / 2, 900, 150, fill(0xFFFFE9A0)); town(c, t, 1720, 0xFF22304E, 0)


V5601 = dict(slug="5601_noche_mas_larga", accent=GOLD, drone=0.02, scene=s_noche, mood="luz", music=0.05, voices=K.VOICES, send="A QUIEN TUVO UN AÑO DURO", rehook=None,
             sfx=[("s2", .1, "bell", .16), ("s4", .1, "bell", .08)], segs=[
    dict(id="h", who="nar", say="El lunes es la noche más larga del año: casi quince horas a oscuras.", cap="La noche *MÁS LARGA*", hold=.1),
    dict(id="s1", who="nar", cut=True, say="En Madrid, el sol se va antes de las seis, y no vuelve hasta pasadas las ocho y media.", cap="De *17:51* a *8:35*", hold=.3),
    dict(id="s2", who="nar", cut=True, say="Pero a las diez menos diez de esa noche, ocurre algo que nadie ve.", cap="Pasa algo que *NADIE VE*", hold=.4),
    dict(id="s3", who="nar", cut=True, say="La oscuridad llega a su tope. Y desde ese momento, empieza a perder.", cap="La luz empieza a *GANAR*", hold=.5),
    dict(id="s4", who="nar", cut=True, say="Primero son unos segundos al día. El uno de febrero, ya serán cincuenta y un minutos más de luz.", cap="Cada día, *MÁS LUZ*", hold=.4),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien ha tenido un año difícil, y dile que el lunes, vuelve la luz.", cap="El lunes *VUELVE* | *LA LUZ*"),
])


def ov_noche(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s4") and lt > .5:
        K.tag(c, W / 2, 1850, "MADRID · HORA DEL SOLSTICIO: IGN", lt - .5, accent=WHITE, size=30)


# ============================ 5602 ADIVINA EL VILLANCICO
C4 = 60
SONGS = [  # (nota MIDI, inicio en tiempos, duración), cue = n.º de notas de la pista, bpm
    dict(t="NAVIDAD, NAVIDAD", s="Jingle Bells · 1857", bpm=200, col=RED, n=[(76, 1), (76, 1), (76, 2), (76, 1), (76, 1), (76, 2), (76, 1), (79, 1), (72, 1.5), (74, .5), (76, 4)]),
    dict(t="NOCHE DE PAZ", s="1818", bpm=150, col=CYAN, n=[(67, 1.5), (69, .5), (67, 1), (64, 3), (67, 1.5), (69, .5), (67, 1), (64, 3), (74, 2), (74, 1), (71, 3)]),
    dict(t="WE WISH YOU…", s="tradicional inglesa", bpm=180, col=GREEN, n=[(67, 1), (72, 1), (72, .5), (74, .5), (72, .5), (71, .5), (69, 1), (69, 1), (69, 1), (74, 1), (74, .5), (76, .5), (74, .5), (72, .5), (71, 1), (67, 1), (67, 1)]),
    dict(t="ADESTE FIDELES", s="siglo XVIII", bpm=160, col=GOLD, n=[(67, 1), (67, 2), (62, 1), (67, 1), (69, 2), (62, 2), (71, 1), (69, 1), (71, 1), (72, 1), (71, 2), (69, 2)]),
]
for s_ in SONGS:
    b = 0; s_["ev"] = []
    for m_, du in s_["n"]:
        s_["ev"].append((b * 60 / s_["bpm"], m_, du * 60 / s_["bpm"])); b += du
    s_["cue"] = s_["ev"][3][0] + s_["ev"][3][2]
    s_["full"] = b * 60 / s_["bpm"]
QSEG = ["h", "q2", "q3", "q4"]; ASEG = ["a1", "a2", "a3", "a4"]
THINK = 1.4


def mbnote(midi, dur):
    """v59: lengüeta de caja de música: fundamental + parcial inarmónico corto + 'clic' de la púa."""
    f = 440 * 2 ** ((midi + 12 - 69) / 12); tt = np.arange(int(1.6 * SR)) / SR
    w = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 2.6) + .35 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 4) + .22 * np.sin(2 * np.pi * 5.4 * f * tt) * np.exp(-tt * 22) + .3 * np.sin(2 * np.pi * f / 2 * tt) * np.exp(-tt * 3)
    return w * np.minimum(1, tt / .002) * .5


def qa(P, i):
    return [s for s in P["segs"] if s["id"] == QSEG[i]][0]["speech"][1] + .12


def aa(P, i):
    return [s for s in P["segs"] if s["id"] == ASEG[i]][0]["a"] + .05


def music_box(V):
    def extra(m, P):
        tt = np.arange(len(m.buf)) / SR
        for i, s in enumerate(SONGS):
            a, b = qa(P, i), [x for x in P["segs"] if x["id"] == QSEG[i]][0]["b"]
            g = np.clip(np.minimum((tt - a + .05) / .05, (b - tt) / .05), 0, 1); m.buf *= 1 - .9 * g
            sg = [x for x in P["segs"] if x["id"] == ASEG[i]][0]
            for t0, n, du in s["ev"][:4]:
                w = mbnote(n, du) * .42; j = int((a + t0) * SR); e = min(len(m.buf), j + len(w)); m.buf[j:e] += w[:e - j]
            for k in range(3):  # tic de la cuenta atrás
                w = K._sfx_wave("tick") * .12; j = int((a + s["cue"] + .1 + k * THINK / 3) * SR); m.buf[j:j + len(w)] += w
            for t0, n, du in s["ev"]:
                at = aa(P, i) + t0
                if at > sg["b"] - .1:
                    break
                vol = .34 if at > sg["speech"][1] else .16
                w = mbnote(n, du) * vol; nn = min(len(w), int((sg["b"] + .25 - at) * SR)); w = w[:nn] * np.minimum(1, np.arange(nn, 0, -1) / (.12 * SR)); j = int(at * SR); e = min(len(m.buf), j + nn); m.buf[j:e] += w[:e - j]
    return extra


def bell(c, x, y, s, hit, col, rot):
    c.save(); c.translate(x, y); c.rotate(rot)
    if hit > 0: K.glow(c, 0, 90 * s, 200 * s, col, hit)
    c.scale(s, s); c.drawLine(0, -900, 0, 0, stroke(0xFF8A5A2A, 7))
    p = skia.Path(); p.moveTo(0, 0); p.cubicTo(62, 4, 66, 70, 74, 120); p.lineTo(96, 156); p.lineTo(-96, 156); p.lineTo(-74, 120); p.cubicTo(-66, 70, -62, 4, 0, 0); p.close()
    c.drawCircle(0 - 14 * math.sin(math.radians(rot)), 164, 22, fill(0xFF8A5A10)); c.drawPath(p, fill(mix(0xFFC98A1E, 0xFFFFF0B0, .25 + .75 * hit))); rect(c, -96, 148, 192, 18, mix(0xFFA86E12, 0xFFFFE080, hit), 9)
    c.drawLine(-38, 40, -52, 120, stroke(0x88FFFFFF, 12))
    q = skia.Path(); q.moveTo(0, 0); q.cubicTo(-70, -60, -90, 20, 0, 4); q.cubicTo(90, 20, 70, -60, 0, 0); c.drawPath(q, fill(col)); c.restore()


BGS = [(0xFF7A1020, 0xFF2A0410), (0xFF0E2E63, 0xFF040A1E), (0xFF0E5A34, 0xFF04200F), (0xFF5A3A0E, 0xFF1E1002)]


def s_vill(c, t, P, V):
    sid, lt, d = seg(P, t); cta_ = sid == "cta"
    i = 3 if cta_ else (QSEG.index(sid) if sid in QSEG else ASEG.index(sid)); s = SONGS[i]; vgrad(c, *BGS[i]); snow(c, t, 80, 5, .55)
    for j in range(14):
        col = (RED, GOLD, GREEN, CYAN)[j % 4]; y = 720 + 22 * math.sin(j * 1.2); K.glow(c, 20 + j * 80, y, 36, col, .4 + .4 * math.sin(t * 4 + j * 2)); c.drawCircle(20 + j * 80, y, 12, fill(col))
    if cta_:
        for j in range(2): bell(c, (230, 850)[j], 830, 1.1, .5 + .5 * math.sin(t * 8 + j * 3), (RED, GREEN)[j], 16 * math.sin(t * 6 + j))
        return
    isq = sid in QSEG; a = qa(P, i) if isq else aa(P, i); u = t - a; ev = s["ev"]
    lo = min(e[1] for e in ev[:4]); hi = max(e[1] for e in ev[:4])
    if isq:
        for j in range(4):
            e = ev[j]; h = math.exp(-(u - e[0]) * 2.4) if u >= e[0] else 0; y = 1010 - 170 * ((e[1] - lo) / max(1, hi - lo) if hi > lo else .5); wob = 5 * math.sin(t * 2.4 + j) + 22 * h * math.sin((u - e[0]) * 16)
            bell(c, 162 + j * 252, y, 1.12, h, s["col"], wob)
            done = u >= e[0]; draw_text(c, "♪" if 0 else str(j + 1), 162 + j * 252, 1330, 70, s["col"] if done else 0x66FFFFFF, shadow=False)
            if h > .1:
                q = u - e[0]; K.emoji(c, "🎵", 162 + j * 252 + 40 * math.sin(q * 5), y - 60 - 200 * q, 100, alpha=clamp(1.2 - q))
        if u > s["cue"]:
            left = clamp(1 - (u - s["cue"]) / THINK); ring(c, W / 2, 1540, 130, left, GOLD if left > .34 else RED); draw_text(c, str(max(1, math.ceil(left * 3))), W / 2, 1588, 140, WHITE, shadow=False)
        else:
            draw_text(c, "¿CUÁL ES?", W / 2, 1570, 120, WHITE, outline=14)
    else:
        cur = [k for k, e in enumerate(ev) if u >= e[0]]; k = cur[-1] if cur else 0; h = math.exp(-(u - ev[k][0]) * 4)
        for j in range(9):
            n = k - 8 + j
            if n >= 0:
                q = u - ev[n][0]; K.emoji(c, ("🎵", "🎶")[n % 2], 200 + (n * 227) % 700, 1640 - 460 * q, 120, alpha=clamp(1.5 - q), rot=12 * math.sin(q * 6 + n))
        bell(c, W / 2, 800, 1.5 + .08 * h, h, s["col"], 14 * math.sin(u * 9) * (.4 + h))
        if pop(c, W / 2, 1290, (lt + .1) / .3):
            rect(c, -490, -120, 980, 240, 0xFFFFF3D6, 44); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-476, -106, 952, 212), 34, 34), stroke(0xFF9A2338, 6)); draw_text(c, s["t"], 0, 20, 92, 0xFF9A2338, shadow=False); draw_text(c, s["s"], 0, 82, 42, INK, shadow=False); c.restore()
    for j in range(4):
        dn = j < i or (j == i and not isq); c.drawCircle(W / 2 - 135 + j * 90, 1780, 22, fill(GOLD if dn else 0x44FFFFFF))


hq = lambda i: SONGS[i]["cue"] + THINK + .15
V5602 = dict(slug="5602_villancico_4_notas", accent=GOLD, drone=0.0, scene=s_vill, mood="luz", music=0.0, voices=K.VOICES, send="A QUIEN MÁS CANTA EN CASA", rehook=None, segs=[
    dict(id="h", who="nar", say="¿Adivinas el villancico, con solo cuatro notas?", cap="¿Qué *VILLANCICO* es?", hold=hq(0)),
    dict(id="a1", who="nar", cut=True, say="Navidad, Navidad, el de calentar.", cap="*UNO* de cuatro", hold=.6),
    dict(id="q2", who="nar", cut=True, say="Vamos con el segundo.", cap="Villancico *2*", hold=hq(1)),
    dict(id="a2", who="nar", cut=True, say="Es Noche de paz, también facilito.", cap="*DOS* de cuatro", hold=.7),
    dict(id="q3", who="nar", cut=True, say="Aquí ya falla mucha gente.", cap="Villancico *3*", hold=hq(2)),
    dict(id="a3", who="nar", cut=True, say="El que todos cantamos en inglés inventado.", cap="El del inglés *INVENTADO*", hold=.5),
    dict(id="q4", who="nar", cut=True, say="Y el último, es el más difícil.", cap="Villancico *4*", hold=hq(3)),
    dict(id="a4", who="nar", cut=True, say="Adeste fideles, el de la misa.", cap="¡*CUATRO* de cuatro!", hold=.5),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien más canta en tu casa. ¿Cuántos has sacado tú?", cap="¿Cuántos | *HAS SACADO*?"),
])

# ============================ 5603 UN MONO EN DINAMARCA
assert all(sum(map(int, str(9 * n))) - 5 == 4 for n in range(1, 11)) and "ABCDEFGHI"[3] == "D" and "DINAMARCA"[4] == "M"


def vortex(c, t, col=PURP, y0=1180):
    for i in range(16):
        q = ((t * .35 + i / 16) % 1) ** 1.6; r = 40 + 1150 * q
        c.save(); c.translate(W / 2, y0); c.rotate(t * 30 + i * 23); c.drawPath((lambda p: (p.addPoly([skia.Point(r * math.cos(a * math.pi / 3), r * math.sin(a * math.pi / 3)) for a in range(6)], True), p)[1])(skia.Path()), stroke(with_alpha(col, .5 * (1 - q) + .08), 6 + 10 * q)); c.restore()


def eye(c, x, y, s, t, look=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); K.glow(c, 0, 0, 420, PURP, .7); bl = 1 - .92 * clamp(1 - abs((t % 2.6) - 2.45) / .12)
    p = skia.Path(); p.moveTo(-300, 0); p.quadTo(0, -270 * bl, 300, 0); p.quadTo(0, 270 * bl, -300, 0); p.close(); c.drawPath(p, fill(WHITE)); c.save(); c.clipPath(p, True)
    xx = 60 * math.sin(t * 1.7) + look; c.drawCircle(xx, 0, 122, fill(0xFF6A2BD9))
    for i in range(24):
        a = i * math.pi / 12 + t * .2; c.drawLine(xx + 60 * math.cos(a), 60 * math.sin(a), xx + 116 * math.cos(a), 116 * math.sin(a), stroke(0xFFC9A6FF, 5))
    c.drawCircle(xx, 0, 56 + 8 * math.sin(t * 5), fill(INK)); c.drawCircle(xx - 34, -36, 22, fill(WHITE)); c.restore(); c.drawPath(p, stroke(GOLD, 12)); c.restore()


def op(c, t, lt, d, sp, big, sub=None, col=GOLD):
    s = K.ease_back(clamp(lt / .35), 1.8) * (1 + .03 * math.sin(t * 6)); K.glow(c, W / 2, 1120, 430, col, .4); c.save(); c.translate(W / 2, 1120); c.scale(s, s); rect(c, -390, -220, 780, 440, 0xF0140A2E, 70); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-390, -220, 780, 440), 70, 70), stroke(col, 10))
    draw_text(c, big, 0, 95 if not sub else 40, 270 if len(big) < 4 else 150, col, shadow=False)
    if sub: draw_text(c, sub, 0, 145, 60, WHITE, shadow=False)
    c.restore(); left = clamp((d - lt) / max(.1, d - sp)) if lt > sp else 1
    rect(c, 190, 1440, 700, 30, 0x44FFFFFF, 15); rect(c, 190, 1440, 700 * left, 30, col, 15)


def s_mono(c, t, P, V):
    sid, lt, d = seg(P, t); vgrad(c, 0xFF2A0F55, 0xFF07020F); sg = K.seg_at(P, t); sp = sg["speech"][1] - sg["a"]
    vortex(c, t)
    if sid == "h":
        eye(c, W / 2, 1130, 1.35, t); draw_text(c, "DEL 1 AL 10", W / 2, 1570, 110, GOLD, outline=14); return
    if sid == "s1": return op(c, t, lt, d, sp, "×9", None, GOLD)
    if sid == "s2": return op(c, t, lt, d, sp, "? + ?", "SUMA SUS DOS CIFRAS", CYAN)
    if sid == "s3": return op(c, t, lt, d, sp, "−5", None, PINK)
    if sid == "s4":
        for i, ch in enumerate("ABCDEFGHI"):
            x, y = 250 + (i % 3) * 290, 900 + (i // 3) * 250; k = K.ease_back(clamp((lt - .08 * i) / .3), 1.7)
            if k > 0:
                c.save(); c.translate(x, y + 8 * math.sin(t * 4 + i)); c.scale(k, k); rect(c, -125, -105, 250, 210, 0xF0140A2E, 36); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-125, -105, 250, 210), 36, 36), stroke(PURP, 5)); draw_text(c, f"{i + 1}", -55, 30, 80, GOLD, shadow=False); draw_text(c, "=", 2, 24, 50, WHITE, shadow=False); draw_text(c, ch, 62, 32, 96, WHITE, shadow=False); c.restore()
        return
    if sid == "s5":
        K.glow(c, W / 2, 1120, 430, CYAN, .4); K.emoji(c, "🌍", W / 2, 1090 + 12 * math.sin(t * 3), 480, rot=6 * math.sin(t * 2)); draw_text(c, "_ _ _ _ _ _", W / 2, 1440, 120, WHITE, outline=10)
        left = clamp((d - lt) / max(.1, d - sp)) if lt > sp else 1; rect(c, 190, 1560, 700, 30, 0x44FFFFFF, 15); rect(c, 190, 1560, 700 * left, 30, CYAN, 15); return
    if sid == "s6":
        n = 1 + int(min(4, max(0, (lt - .2) / .28)))
        for i in range(6):
            x = 165 + i * 150; hot = i == 4 and lt > 1.3; rect(c, x - 62, 900, 124, 150, GOLD if hot else 0xF0140A2E, 26); draw_text(c, "?" if i != 4 else "5.ª", x, 1005, 84 if i != 4 else 66, INK if hot else (WHITE if i < n else 0x55FFFFFF), shadow=False)
        for i, e in enumerate("🐾🐾🐾"):
            K.emoji(c, e, 300 + i * 240, 1300 + 20 * math.sin(t * 5 + i), 190, rot=15 * math.sin(t * 3 + i))
        left = clamp((d - lt) / max(.1, d - sp)) if lt > sp else 1; rect(c, 190, 1560, 700, 30, 0x44FFFFFF, 15); rect(c, 190, 1560, 700 * left, 30, GREEN, 15); return
    if sid == "s7":
        K.glow(c, W / 2, 1200, 600, RED, .6); k = K.ease_back(clamp((lt - .0) / .4), 1.6)
        c.save(); c.translate(W / 2, 1200); c.scale(k, k); dk_flag(c, t); c.restore()
        j = abs(math.sin(t * 5)); K.emoji(c, "🐒", W / 2, 1180 - 90 * j, 440 * clamp((lt - .25) / .25), rot=12 * math.sin(t * 5))
        bar(c, "DINAMARCA", 1650, 100, WHITE, 0xFFC8102E, clamp((lt - .5) / .3)); return
    K.emoji(c, "🐒", W / 2, 900 - 50 * abs(math.sin(t * 6)), 300, rot=10 * math.sin(t * 6))


def dk_flag(c, t):
    w, h = 900, 681; c.save(); c.rotate(3 * math.sin(t * 2)); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 30, 30), True); rect(c, -w / 2, -h / 2, w, h, 0xFFC8102E); u = h / 28; rect(c, -w / 2 + 12 * u, -h / 2, 4 * u, h, WHITE); rect(c, -w / 2, -h / 2 + 12 * u, w, 4 * u, WHITE); c.restore()


V5603 = dict(slug="5603_sumo_resto_animal", accent=GOLD, drone=0.03, scene=s_mono, mood="misterio", music=0.05, voices=K.VOICES, send="Y PÍDELE SOLO EL ANIMAL", rehook=None,
             sfx=[("s7", .05, "bell", .16)] + [(s, f"e{x}", "tick", .12) for s in ("s1", "s2", "s3", "s4", "s5", "s6") for x in (.2, .9, 1.6)], segs=[
    dict(id="h", who="nar", say="Piensa un número del uno al diez, y te adivino un animal.", cap="Te voy a *LEER LA MENTE*", hold=.4),
    dict(id="s1", who="nar", cut=True, say="Multiplica tu número por nueve.", cap="Multiplícalo *POR 9*", hold=1.9),
    dict(id="s2", who="nar", cut=True, say="Si te salen dos cifras, súmalas entre ellas.", cap="*SUMA* las dos", hold=1.7),
    dict(id="s3", who="nar", cut=True, say="Y ahora, réstale cinco.", cap="*RESTA 5*", hold=1.8),
    dict(id="s4", who="nar", cut=True, say="Cambia tu número por su letra.", cap="Busca *TU LETRA*", hold=1.7),
    dict(id="s5", who="nar", cut=True, say="Piensa un país de Europa que empiece por esa letra.", cap="Un *PAÍS* de Europa", hold=2.3),
    dict(id="s6", who="nar", cut=True, say="Y con la quinta letra de ese país, un animal.", cap="5.ª letra: *UN ANIMAL*", hold=2.4),
    dict(id="s7", who="nar", cut=True, say="¿Y qué hace un mono en Dinamarca?", cap="¿Un *MONO* en *DINAMARCA*?", hold=.8),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a alguien, y pídele solo el animal. ¿Cuál te ha salido a ti?", cap="¿*QUÉ ANIMAL* | te ha salido?"),
])

# ============================ 5604 ¿QUIÉN SE HA COMIDO EL TURRÓN?
WHO = [("👵", "LA ABUELA", "«Ha sido el CUÑADO»", GOLD), ("🧔", "EL CUÑADO", "«Ha sido PAPÁ»", CYAN), ("👨", "PAPÁ", "«El cuñado MIENTE»", GREEN), ("👧", "LA NIÑA", "«Yo NO he sido»", PINK)]
def _truth(g):
    cu = g == 2; return [g == 1, cu, not cu, g != 3]
assert [g for g in range(4) if sum(_truth(g)) == 1] == [3] and _truth(3) == [False, False, True, False]
TALK = {"s2": 0, "s3": 1, "s4": 2, "s5": 3}


def turron(c, x, y, s, t, bites):
    c.save(); c.translate(x, y); c.scale(s, s); c.drawOval(skia.Rect(-330, 20, 330, 130), fill(0xFFE9EEF8)); c.drawOval(skia.Rect(-270, 34, 270, 108), fill(0xFFC9D2E6))
    if bites < 1:
        rect(c, -210, -50, 420, 110, 0xFFF3DDA8, 14); q = random.Random(2)
        for _ in range(26): c.drawOval(skia.Rect.MakeXYWH(q.uniform(-200, 170), q.uniform(-44, 36), 34, 18), fill(q.choice([0xFFB97A3E, 0xFFD9A066])))
    else:
        q = random.Random(3)
        for _ in range(22): c.drawCircle(q.gauss(0, 110), 70 + q.gauss(0, 12), q.uniform(4, 11), fill(q.choice([0xFFB97A3E, 0xFFF3DDA8])))
    c.restore()


def lineup(c, t, on=None, nshow=0, verdict=None, vk=0.0, y0=740):
    """v59: 4 fichas de sospechosos en 2×2 con su frase (se quedan en pantalla para poder razonar). verdict = lista de bool (verdad/mentira)."""
    for i, (em, nm, tx, col) in enumerate(WHO):
        x, y = 40 + (i % 2) * 510, y0 + (i // 2) * 480; hot = i in on if isinstance(on, tuple) else on == i; s = 1 + (.035 + .01 * math.sin(t * 9) if hot else 0)
        c.save(); c.translate(x + 245, y + 225); c.scale(s, s)
        if hot: K.glow(c, 0, 0, 360, col, .5)
        rect(c, -245, -225, 490, 450, 0xFF1A2340, 40)
        for j in range(5): c.drawLine(-235, -190 + j * 52, 235, -190 + j * 52, stroke(0x22FFFFFF, 3))
        K.emoji(c, em, 0, -108 + (10 * abs(math.sin(t * 11)) if hot else 3 * math.sin(t * 2 + i)), 190, rot=4 * math.sin(t * 3 + i))
        draw_text(c, nm, 0, 78, 54, col, shadow=False)
        if i < nshow: rect(c, -228, 104, 456, 100, WHITE, 26); draw_text(c, tx, 0, 168, 41, INK, shadow=False)
        else: draw_text(c, "…" , 0, 160, 60, 0x66FFFFFF, shadow=False)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-245, -225, 490, 450), 40, 40), stroke(col if hot else 0x55FFFFFF, 9 if hot else 4))
        if verdict is not None and vk > .22 * i and pop(c, 130, -150, (vk - .22 * i) / .3):
            c.rotate(-10); v = verdict[i]; rect(c, -115, -42, 230, 84, GREEN if v else RED, 20); draw_text(c, "VERDAD" if v else "MIENTE", 0, 18, 50, INK if v else WHITE, shadow=False); c.restore()
        c.restore()


def s_tur(c, t, P, V):
    sid, lt, d = seg(P, t); vgrad(c, 0xFF31406E, 0xFF0A0E1E)
    if sid == "h":
        a = .25 * math.sin(t * 2.2)  # foco de interrogatorio que se balancea
        p = skia.Path(); lx = W / 2; p.moveTo(lx, 620); p.lineTo(lx - 520 + 500 * a, 1700); p.lineTo(lx + 520 + 500 * a, 1700); p.close(); c.drawPath(p, fill(0x33FFE9A0)); K.glow(c, W / 2 + 200 * a, 1420, 420, GOLD, .5)
        turron(c, W / 2, 1480, 1.25, t, 0 if lt < .55 else 1)
        for i, (em, *_r) in enumerate(WHO): K.emoji(c, em, 165 + i * 250, 1120 + 14 * abs(math.sin(t * 5 + i)), 230, rot=5 * math.sin(t * 4 + i))
        if lt > .55: K.emoji(c, "❓", W / 2, 1420 - 30 * abs(math.sin(t * 6)), 170)
        return
    if sid == "s1": lineup(c, t); bar(c, "1 VERDAD · 3 MENTIRAS", 1740, 64, GOLD, INK, clamp((lt - d * .4) / .3)); return
    if sid in TALK:
        i = TALK[sid]; lineup(c, t, i if lt < (K.seg_at(P, t)["speech"][1] - K.seg_at(P, t)["a"] + .2) else None, i + 1)
        sp = K.seg_at(P, t)["speech"][1] - K.seg_at(P, t)["a"]
        if sid == "s5" and lt > sp:
            left = clamp((d - lt) / (d - sp)); rect(c, 60, 1724, 960, 100, 0xF00B0D14, 50); rect(c, 60, 1724, 960 * left, 100, GOLD if left > .3 else RED, 50); draw_text(c, "¿QUIÉN HA SIDO? PÁUSALO", W / 2, 1792, 54, WHITE, outline=8)
        return
    if sid == "s6":
        lineup(c, t, (1, 2) if lt < d * .55 else None, 4, [False, False, True, False] if lt > d * .55 else None, lt - d * .55)
        if lt < d * .55:
            bar(c, "UNO DE LOS DOS DICE LA VERDAD", 1740, 52, RED, WHITE, clamp((lt - .5) / .3))
        else: bar(c, "LOS DEMÁS MIENTEN", 1740, 64, RED, WHITE, clamp((lt - d * .6) / .3))
        return
    if sid == "s7":
        K.glow(c, W / 2, 1150, 600, PINK, .7)
        for i in range(12):
            a = i * math.pi / 6 + t * .4; p = skia.Path(); p.moveTo(W / 2, 1150); p.lineTo(W / 2 + 1300 * math.cos(a), 1150 + 1300 * math.sin(a)); p.lineTo(W / 2 + 1300 * math.cos(a + .2), 1150 + 1300 * math.sin(a + .2)); p.close(); c.drawPath(p, fill(0x22FFFFFF))
        s = K.ease_back(clamp(lt / .35), 1.8); K.emoji(c, "👧", W / 2, 1130, 560 * s, rot=5 * math.sin(t * 6)); q = random.Random(8)
        for _ in range(16): c.drawCircle(W / 2 + q.gauss(0, 75), 1290 + q.gauss(0, 26), q.uniform(5, 12), fill(with_alpha(q.choice([0xFFB97A3E, 0xFFF3DDA8]), clamp(lt * 3 - .5))))
        if pop(c, W / 2, 1580, (lt - .5) / .3):
            rect(c, -330, -80, 660, 160, WHITE, 44); draw_text(c, "«Yo NO he sido»", 0, 24, 76, INK, shadow=False); c.drawLine(-290, 4, 290, 4, stroke(RED, 12)); c.restore()
        return
    for i, x in enumerate((300, 780)): K.emoji(c, "👧🧔"[i], x, 900 + 16 * abs(math.sin(t * 6 + i)), 260, rot=7 * math.sin(t * 5 + i))


V5604 = dict(slug="5604_quien_comio_turron", accent=GOLD, drone=0.02, scene=s_tur, mood="misterio", music=0.045, voices=K.VOICES, send="A TU CUÑADO, A VER SI LO SACA", rehook=None,
             sfx=[("h", .55, "bubble", .25), ("s6", 0.1, "bell", .08), ("s7", .0, "bell", .16)] + [("s5", f"e{x}", "tick", .2) for x in (.1, 1.1, 2.1, 3.1)], segs=[
    dict(id="h", who="nar", say="¿Quién se ha comido el último trozo de turrón?", cap="¿*QUIÉN* ha sido?", hold=.2),
    dict(id="s1", who="nar", cut=True, say="Hay cuatro sospechosos, pero solo uno dice la verdad.", cap="Solo *UNO* dice la verdad", hold=.2),
    dict(id="s2", who="nar", cut=True, say="La abuela dice que ha sido el cuñado.", cap="La *ABUELA*", hold=.1),
    dict(id="s3", who="nar", cut=True, say="El cuñado dice que ha sido papá.", cap="El *CUÑADO*", hold=.1),
    dict(id="s4", who="nar", cut=True, say="Papá dice que el cuñado está mintiendo.", cap="*PAPÁ*", hold=.1),
    dict(id="s5", who="nar", cut=True, say="Y la niña jura que ella no ha sido.", cap="La *NIÑA*", hold=4.0),
    dict(id="s6", who="nar", cut=True, say="Papá y el cuñado se contradicen: uno de los dos dice la verdad. Así que los demás, mienten.", cap="Los demás *MIENTEN*", hold=.5),
    dict(id="s7", who="nar", cut=True, say="Y la niña, había dicho que ella no.", cap="¡Ha sido *LA NIÑA*!", hold=.7),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu cuñado, a ver si lo saca. ¿Tú a quién habías acusado?", cap="¿A quién | *HAS ACUSADO*?"),
])
no = lambda c, t, P: None
VIDEOS = {"5601": V5601, "5602": V5602, "5603": V5603, "5604": V5604}
OVS = {"5601": ov_noche, "5602": no, "5603": no, "5604": no}
EXTRA = {"5602": music_box}
def make_scene(k, V):
    def scene(c, t, P):
        V["scene"](c, t, P, V); OVS[k](c, t, P)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        for k, V in VIDEOS.items():
            if len(sys.argv) > 2 and k not in sys.argv[2].split(","):
                continue
            for who in ("nar", "q"):
                vo = V["voices"][who]; ss = [s for s in V["segs"] if s["who"] == who]
                if ss:
                    print(k, who, check_voice.check(ss, speed=vo[1], voice=vo[0]), flush=True)
        print("FALLBACK", getattr(K.voice, "FALLBACK_USED", None)); raise SystemExit
    if arg == "dur":
        for k, V in VIDEOS.items():
            P = K.plan(V); print(k, round(P["total"], 1), {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    pv = None
    if len(sys.argv) > 2:
        pv = "auto" if sys.argv[2] == "p" else [float(x) for x in sys.argv[2].split(",")]
    for k in (list(VIDEOS) if arg == "all" else arg.split(",")):
        V = VIDEOS[k]; K.run(V, make_scene(k, V), OUT, preview=pv, extra_audio=EXTRA[k](V) if k in EXTRA else None)
