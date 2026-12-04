"""Producción 04/12/2026 — RETO 10.000, día 5. Todo 2D (el 3D hunde vistas, AVISO 27/11). VOZ: gana el A/B → core.VOICES (= supertonicR:5) en los 4.
  4201 EXPLOTAR · RANKING TOP 5 con emoji y nº 1 al final: '¿qué animal duerme MENOS?' (encaja con el nombre de la cuenta).
       U. Washington, Neuroscience for Kids 'How Much Do Animals Sleep?' (tabla de Siegel 2022, Campbell y Tobler 1984, Gravett 2017…):
       elefante africano salvaje 2,1 h · caballo 2,9 · burro 3,1 · vaca 3,9 (elefante asiático 3,9: misma especie que el nº 1, no se repite) ·
       delfín mular 4,0 · jirafa 4,5 (fuera del top) · humano adulto 8 · gato 12,1 · murciélago marrón 19,9 (Guinness 1969).
  4202 EXPLORAR · POV en segunda persona (formato no publicado en 7 días): la TREGUA DE NAVIDAD de 1914. IWM ('Christmas trees on top of their
       parapets', 'lighted objects', carols) + Smithsonian ('Silent Night' / 'The First Noel'; 'literally hundreds of each side were out in no
       man's land shaking hands'; 'cigarettes, schnapps and chocolate'; 'whisky and some cigars'; fútbol 'in at least three or four places between
       troops from the opposing armies'; 'no further truce until the general armistice of November 1918'). Siluetas a contraluz (no monigote:
       el storytime con monigote del 30/11 hizo 260).
  4203 EXPLOTAR · MITO DE NAVIDAD con voto: '¿la flor de Pascua mata a tu gato?' → NO. Krenzelok, Jacobsen y Aronis, Am J Emerg Med 1996
       (vía Illinois Extension 19/12/2020): 22.793 exposiciones (1985–1992), 0 muertes, 92 % sin síntomas, 96 % sin tratamiento. ASPCA:
       'Irritating to the mouth and stomach, sometimes causing vomiting, but generally over-rated in toxicity'. Giro: los LIRIOS (ASPCA/FDA:
       daño renal en gatos).
  4204 EXPLORAR · CALENDARIO NAVIDAD (uvas) como mito con voto: '¿las uvas nacieron en 1909?' → ANTES. La Correspondencia de España,
       1/1/1896, p. 3 ('A las doce en punto de la noche saludaron los ministros la entrada del nuevo año comiendo ricas uvas'); El Imparcial
       29/12/1898 (anuncio 'Las uvas de la suerte'); 1909 = 'la historia más extendida' (Directo al Paladar 30/12/2025); uva embolsada del
       Vinalopó (bolsa de papel, principios del s. XX)."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, hc
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF


def seg(P, t):
    sg = K.seg_at(P, t)
    return sg["id"], t - sg["a"], sg["b"] - sg["a"]


def ease_io(x):
    x = clamp(x); return x * x * (3 - 2 * x)


def rect(c, x, y, w, h, col, r=0):
    p = fill(col)
    if r:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), p)
    else:
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), p)


def vgrad(c, top, bot):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [top, bot])))


def stars(c, t, n=90, seed=3, ymax=1100, a=1.0):
    r = random.Random(seed)
    for i in range(n):
        x, y, s = r.uniform(0, W), r.uniform(0, ymax), r.uniform(1.2, 3.2)
        tw = .55 + .45 * math.sin(t * r.uniform(1, 3) + i)
        c.drawCircle(x, y, s, fill(with_alpha(WHITE, a * tw)))


def snow(c, t, n=120, seed=7, a=.8):
    r = random.Random(seed)
    for i in range(n):
        x0, sp, s = r.uniform(0, W), r.uniform(40, 120), r.uniform(2, 6)
        y = (r.uniform(0, H) + t * sp) % H
        x = x0 + 30 * math.sin(t * .8 + i)
        c.drawCircle(x, y, s, fill(with_alpha(WHITE, a * .7)))


# ============================ 4201 ranking: ¿qué animal duerme menos?
RANK = [(5, "🐬", "DELFÍN", 4.0, "4 h"), (4, "🐄", "VACA", 3.9, "3,9 h"), (3, "🫏", "BURRO", 3.1, "3,1 h"),
        (2, "🐴", "CABALLO", 2.9, "2,9 h"), (1, "🐘", "ELEFANTE", 2.1, "2,1 h")]
assert [r[3] for r in RANK] == sorted((r[3] for r in RANK), reverse=True)
assert all(r[3] < 4.5 for r in RANK)  # la jirafa (4,5 h) queda fuera del top 5


def reveal_at(sid, lt, d):
    if sid == "h":
        return 0, None
    if sid == "s1":
        return 1, lt - .9
    if sid == "s2":
        return 2, lt - .9
    if sid == "s3":
        return (3, lt - .9) if lt < d * .42 else (4, lt - d * .42)
    if sid == "s4":
        return 5, lt - .9
    return 5, 9


def moon(c, x, y, r, a=1.0):
    K.glow(c, x, y, r * 2.4, 0xFFFFE9A8, .35 * a)
    c.drawCircle(x, y, r, fill(with_alpha(0xFFFFF1C4, a)))
    c.drawCircle(x + r * .42, y - r * .25, r * .88, fill(with_alpha(0xFF0B1230, a)))


def s_sleep(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0B1230, 0xFF04060F)
    stars(c, t, 70, 11, 1900, .6)
    n, la = reveal_at(sid, lt, d)
    if sid != "h":
        moon(c, W - 150, 760, 50)
    for i, (pos, em, name, hrs, lab) in enumerate(RANK if sid != "h" else []):
        y = 880 + (pos - 1) * 150
        shown = i < n
        rect(c, 70, y - 62, W - 140, 124, 0x22FFFFFF if not shown else 0x3DFFFFFF, 24)
        draw_text(c, f"{pos}", 130, y + 22, 64, GOLD if pos == 1 else WHITE)
        if shown:
            k = 1.0 if (i < n - 1 or la is None) else ease_out(clamp(la / .5))
            K.emoji(c, em, 250, y, 96 * (.5 + .5 * k), alpha=k)
            draw_text(c, name, 330, y - 8, 44, WHITE, align="left", shadow=False)
            # barra = horas de sueño sobre las 24 del día
            rect(c, 330, y + 20, W - 560, 20, 0x33FFFFFF, 10)
            rect(c, 330, y + 20, max(12, (W - 560) * hrs / 24 * k), 20, CYAN if pos > 1 else GOLD, 10)
            draw_text(c, lab, W - 120, y + 18, 46, GOLD if pos == 1 else CYAN, align="right", shadow=False)
        else:
            draw_text(c, "?", 250, y + 22, 72, 0x66FFFFFF, shadow=False)
    if sid != "h" and n >= 1:
        draw_text(c, "HORAS DE SUEÑO AL DÍA (DE 24)", W / 2, 1690, 32, 0x99FFFFFF, shadow=False)
    if la is not None and 0 <= la < 1.6 and n > 0:
        pos, em, name, hrs, lab = RANK[n - 1]
        a = 1 - ease_io((la - 1.0) / .6)
        s = K.ease_back(clamp(la / .35), 2.2)
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .55 * a)))
        K.glow(c, W / 2, 1180, 300, GOLD if pos == 1 else CYAN, .7 * a)
        K.emoji(c, em, W / 2, 1150, 380 * s, alpha=a)
        draw_text(c, lab, W / 2, 1450, 120 * s, GOLD if pos == 1 else CYAN, alpha=a, outline=12)
    if sid == "h":
        moon(c, W / 2, 1150, 120)
        for j, em in enumerate(["🐬", "🐄", "🫏", "🐴", "🐘"]):
            ang = t * 1.1 + j * 2 * math.pi / 5
            K.emoji(c, em, W / 2 + 360 * math.cos(ang), 1150 + 260 * math.sin(ang), 160, alpha=.9)
        for j in range(3):  # zZz que suben
            u = (t * .6 + j / 3) % 1
            draw_text(c, "z", W / 2 + 60 + 90 * u, 1000 - 260 * u, 50 + 70 * u, with_alpha(WHITE, 1 - u), shadow=False)
    if sid == "cta":
        a = ease_out(clamp(lt / .5))
        rect(c, 120, 1580, W - 240, 120, with_alpha(0xFF1B2A55, a), 30)
        K.emoji(c, "🧍", 200, 1640, 80, alpha=a)
        draw_text(c, "TÚ: 8 h · TU GATO: 12 h", W / 2 + 40, 1660, 48, with_alpha(WHITE, a), shadow=False)


V4201 = dict(slug="4201_top5_duerme_menos", accent=GOLD, drone=0.02, scene=s_sleep, mood="misterio", music=0.035, voices=K.VOICES,
             send="AL QUE DUERME 4 HORAS", dare=("s2", "MÁNDASELO AL QUE NO DUERME", 1840),
             rehook=("s3", "¿Y LA JIRAFA? NI ENTRA"), reveal=("s4", "EL Nº 1"),
             sfx=[("s1", .9, "click", .2), ("s2", .9, "click", .2), ("s4", .9, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Qué animal duerme menos horas al día? El número uno duerme mucho menos que tú.",
         cap="¿Qué animal duerme *MENOS*?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Número cinco: el delfín, que duerme unas cuatro horas al día.",
         cap="5. Delfín: | *4 horas*", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Número cuatro: la vaca, que no llega ni a las cuatro horas.",
         cap="4. Vaca: | *3,9 horas*", hold=0.25),
    dict(id="s3", who="nar", cut=True, say="Tres: el burro, con poco más de tres. Y el número dos es el caballo, que duerme menos de tres horas.",
         cap="2. *CABALLO*: | 2,9 horas", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y el número uno es el elefante salvaje: en un estudio de dos mil diecisiete, dormían unas dos horas al día.",
         cap="1. *EL ELEFANTE*: | 2 horas", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Tú necesitas unas ocho. Mándaselo a tu amigo que duerme cuatro horas y dice que le basta.",
         cap="¿Cuántas duermes tú? | *COMENTA*"),
])


def ov_sleep(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s4") and lt > 1.6:
        K.tag(c, W / 2, 1840, "U. WASHINGTON · GRAVETT ET AL. 2017" if sid == "s4" else "U. WASHINGTON · TABLA DE SUEÑO", lt - 1.6,
              accent=WHITE, size=28)


# ============================ 4202 POV: la tregua de Navidad de 1914
def sandbags(c, y, col, seed, h=90, a=1.0):
    r = random.Random(seed)
    x = -40
    while x < W + 40:
        w = r.uniform(110, 160)
        for row in range(2):
            yy = y + row * h * .5 - r.uniform(0, 8)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + row * 50, yy, w, h * .55), 22, 22), fill(with_alpha(col, a)))
        x += w - 10


def soldier(c, x, y, s, col, helmet="cap", arm=0.0, walk=0.0):
    """Silueta a contraluz: gorra (británico) o casco de pincho (alemán). arm = brazo extendido (0–1)."""
    p = fill(col)
    leg = 18 * math.sin(walk) * s
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 24 * s, y - 150 * s, 48 * s, 95 * s), 16 * s, 16 * s), p)  # torso con abrigo
    c.drawLine(x - 10 * s, y - 60 * s, x - 10 * s - leg, y, stroke(col, 18 * s))
    c.drawLine(x + 10 * s, y - 60 * s, x + 10 * s + leg, y, stroke(col, 18 * s))
    c.drawCircle(x, y - 172 * s, 22 * s, p)
    if helmet == "cap":
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 26 * s, y - 198 * s, 52 * s, 16 * s), 6 * s, 6 * s), p)
        c.drawRect(skia.Rect.MakeXYWH(x - 4 * s, y - 186 * s, 34 * s, 6 * s), p)
    else:
        c.drawOval(skia.Rect.MakeXYWH(x - 26 * s, y - 200 * s, 52 * s, 34 * s), p)
        c.drawLine(x, y - 200 * s, x, y - 226 * s, stroke(col, 6 * s))
    ax = x + (20 + 46 * arm) * s
    c.drawLine(x + 16 * s, y - 135 * s, ax, y - (105 + 20 * arm) * s, stroke(col, 15 * s))


def xmas_tree(c, x, y, s, a, t, i):
    if a <= 0:
        return
    K.glow(c, x, y - 40 * s, 120 * s, 0xFFFFC66B, .45 * a)
    path = skia.Path(); path.moveTo(x, y - 110 * s); path.lineTo(x - 42 * s, y); path.lineTo(x + 42 * s, y); path.close()
    c.drawPath(path, fill(with_alpha(0xFF0E2A1A, a)))
    for k in range(5):
        fx = x + (k - 2) * 14 * s * (1 - k * .05); fy = y - 18 * s - (k % 3) * 26 * s
        fl = .7 + .3 * math.sin(t * 9 + i * 3 + k)
        c.drawCircle(fx, fy, 5 * s, fill(with_alpha(0xFFFFD37A, a * fl)))


def note(c, x, y, size, col, a):
    """Corchea dibujada (la fuente no trae el glifo ♪: salían cajas)."""
    if a <= 0:
        return
    s = size / 60; p = fill(with_alpha(col, a))
    c.save(); c.translate(x, y); c.rotate(-18)
    c.drawOval(skia.Rect.MakeXYWH(-16 * s, -11 * s, 32 * s, 22 * s), p); c.restore()
    c.drawRect(skia.Rect.MakeXYWH(x + 10 * s, y - 58 * s, 6 * s, 56 * s), p)
    pa = skia.Path(); pa.moveTo(x + 16 * s, y - 58 * s); pa.quadTo(x + 40 * s, y - 40 * s, x + 34 * s, y - 18 * s); pa.lineTo(x + 30 * s, y - 22 * s)
    pa.quadTo(x + 32 * s, y - 38 * s, x + 16 * s, y - 44 * s); pa.close(); c.drawPath(pa, p)
    K.glow(c, x, y - 20 * s, 50 * s, col, .25 * a)


def s_truce(c, t, P, V):
    sid, lt, d = seg(P, t)
    tl = P["tl"]
    vgrad(c, 0xFF070B1E, 0xFF151A2E)
    stars(c, t, 120, 5, 1000, .9)
    # bengala que cae (luz fría) en el gancho
    if sid == "h":
        fy = 300 + 120 * lt
        K.glow(c, 760, fy, 520, 0xFFBFD8FF, .55)
        c.drawCircle(760, fy, 10, fill(WHITE))
    # tierra de nadie
    c.drawRect(skia.Rect.MakeXYWH(0, 1180, W, H - 1180), fill(0xFF1A1C24))
    for k in range(9):  # postes con alambre
        px = 60 + k * 125
        c.drawLine(px, 1235, px + 6, 1185, stroke(0xFF2C2F3A, 6))
        c.drawLine(px, 1205, px + 125, 1210 + 8 * math.sin(k), stroke(0xFF2C2F3A, 2.5))
    # trinchera alemana (lejos)
    sandbags(c, 1120, 0xFF23262F, 2, 70)
    # árboles en el parapeto alemán (s1 en adelante)
    a_tree = 0 if sid == "h" else ease_out(clamp((t - tl["s1"][0] - .6) / 1.2))
    for i, x in enumerate([150, 420, 690, 960]):
        xmas_tree(c, x, 1130, 1.7, clamp(a_tree * 1.6 - i * .2), t, i)
    # villancicos: notas doradas desde allí, azules desde aquí (s2)
    if t > tl["s2"][0]:
        u0 = t - tl["s2"][0]
        for j in range(10):
            u = (u0 * .5 + j / 10) % 1
            note(c, 120 + j * 90 + 30 * math.sin(u * 6), 1100 - 420 * u, 60, GOLD, (1 - u) * clamp(u0))
        if u0 > d * .45 if sid == "s2" else True:
            for j in range(8):
                u = (u0 * .45 + j / 8) % 1
                note(c, 200 + j * 100, 1650 - 520 * u, 66, CYAN, (1 - u) * .9)
    # soldados que salen a la tierra de nadie (s3) y fútbol (s4)
    meet = 0 if t < tl["s3"][0] else ease_io((t - tl["s3"][0] - .3) / 2.4)
    leave = 0 if t < tl["s4"][0] + d * .55 or sid not in ("s4",) else ease_io((lt - d * .55) / 1.2)
    if sid == "cta":
        leave = 1
    if meet > 0:
        for k in range(4):
            yb = 1360 + k * 70
            xl = lerp(-120 - k * 60, 300 + k * 40, meet * (1 - leave))
            xr = lerp(W + 120 + k * 60, 780 - k * 40, meet * (1 - leave))
            sc = 1.3 + k * .18
            soldier(c, xl, yb, sc, 0xFF0A0C12, "cap", arm=meet, walk=t * 6 * (meet < 1))
            soldier(c, xr, yb, sc, 0xFF0A0C12, "pick", arm=meet, walk=t * 6 * (meet < 1))
        if sid == "s3" and meet > .9:
            k2 = clamp((lt - 2.8) / .5)
            for j, em in enumerate(["🍫", "🤝", "🍫"]):
                K.emoji(c, em, 420 + j * 120, 1200 - 40 * math.sin(t * 3 + j), 90 * k2, alpha=k2)
    if sid == "s4":
        bx = W / 2 + 260 * math.sin(lt * 2.2)
        by = 1430 - abs(math.sin(lt * 4.4)) * 220
        K.emoji(c, "⚽", bx, by, 90, alpha=1 - leave)
        if lt > d * .55:
            hc.stamp(c, "PROHIBIDO", W / 2, 1000, lt - d * .55, 0.1, 120, RED)
    # nuestra trinchera (cerca)
    sandbags(c, 1640, 0xFF0D0F16, 9, 150)
    if sid == "h":  # tu casco y tu fusil, en primer plano
        soldier(c, 220, 1900, 2.2, 0xFF05060A, "cap")
        hc.big(c, "24 DIC 1914", W / 2, 950, 110, GOLD, lt, .3, outline=12)
    snow(c, t, 90, 4, .7)
    if sid == "cta":
        a = ease_out(clamp(lt / .5))
        hc.big(c, "¿SALDRÍAS?", W / 2, 960, 140, GOLD, lt, .1, outline=14)
        for j, (txt, col) in enumerate([("SÍ", GREEN), ("NO", RED)]):
            x = W / 2 + (j * 2 - 1) * 200
            rect(c, x - 150, 1580, 300, 120, with_alpha(col, .9 * a), 60)
            draw_text(c, txt, x, 1665, 76, with_alpha(WHITE, a), shadow=False)


V4202 = dict(slug="4202_pov_tregua_1914", accent=GOLD, drone=0.02, scene=s_truce, mood="misterio", music=0.04, voices=K.VOICES,
             send="A QUIEN DICE QUE LA NAVIDAD NO IMPORTA", dare=("s3", "MÁNDASELO A TU ABUELO", 1840),
             rehook=("s3", "Y ENTONCES…"), sfx=[("s4", "e0.2", "bell", .15)], segs=[
    dict(id="h", who="nar", say="Es Nochebuena de mil novecientos catorce, estás en una trinchera, y el enemigo empieza a cantar.",
         cap="POV: Nochebuena de *1914*", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Encima de la trinchera alemana aparecen árboles de Navidad con luces.",
         cap="*ÁRBOLES DE NAVIDAD* | en la trinchera enemiga", hold=0.3),
    dict(id="s2", who="nar", cut=True, say="Cantan Noche de paz, y desde tu lado les contestan con otro villancico.",
         cap="Cantan *NOCHE DE PAZ*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="Y entonces, cientos de soldados salen a la tierra de nadie, se dan la mano y se cambian chocolate y tabaco.",
         cap="Salen a *LA TIERRA DE NADIE*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Hasta jugaron al fútbol. Luego los mandos lo prohibieron, y no hubo otra tregua así en toda la guerra.",
         cap="Jugaron al *FÚTBOL*… | y luego, *PROHIBIDO*", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="¿Tú habrías salido? Dímelo en los comentarios, y mándaselo a quien diga que la Navidad ya no significa nada.",
         cap="¿Habrías salido? | *SÍ o NO*"),
])


def ov_truce(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s3", "s4") and lt > 1.4:
        K.tag(c, W / 2, 1840, "IMPERIAL WAR MUSEUM · SMITHSONIAN", lt - 1.4, accent=WHITE, size=30)


# ============================ 4203 mito: ¿la flor de Pascua mata a tu gato?
def poinsettia(c, x, y, s, t, a=1.0, sway=0.0):
    c.save(); c.translate(x, y); c.rotate(sway * math.sin(t * 1.4) * 4)
    # maceta
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-90 * s, 120 * s, 180 * s, 150 * s), 18 * s, 18 * s), fill(with_alpha(0xFFB5652B, a)))
    c.drawRect(skia.Rect.MakeXYWH(-100 * s, 110 * s, 200 * s, 34 * s), fill(with_alpha(0xFFCF7A3A, a)))
    for k in range(7):  # hojas verdes
        ang = k * 2 * math.pi / 7 + .2
        c.save(); c.rotate(math.degrees(ang)); c.drawOval(skia.Rect.MakeXYWH(-28 * s, -190 * s, 56 * s, 170 * s), fill(with_alpha(0xFF1F6B35, a))); c.restore()
    for k in range(9):  # brácteas rojas
        ang = k * 2 * math.pi / 9
        c.save(); c.rotate(math.degrees(ang) + 2 * math.sin(t * 2 + k)); c.drawOval(skia.Rect.MakeXYWH(-30 * s, -150 * s, 60 * s, 150 * s), fill(with_alpha(0xFFD91F33 if k % 2 else 0xFFC0142A, a))); c.restore()
    for k in range(6):
        c.drawCircle(10 * s * math.cos(k), 10 * s * math.sin(k), 9 * s, fill(with_alpha(0xFFF2D13A, a)))
    c.restore()


def lily(c, x, y, s, t, a=1.0):
    c.save(); c.translate(x, y)
    c.drawLine(0, 0, 0, 320 * s, stroke(with_alpha(0xFF2F7A3E, a), 14 * s))
    for k in range(6):
        c.save(); c.rotate(k * 60 + 3 * math.sin(t * 2)); c.drawOval(skia.Rect.MakeXYWH(-26 * s, -150 * s, 52 * s, 150 * s), fill(with_alpha(0xFFF7F3EA, a))); c.restore()
    for k in range(6):
        ang = k * math.pi / 3 + .5
        c.drawLine(0, 0, 70 * s * math.cos(ang), 70 * s * math.sin(ang) - 20 * s, stroke(with_alpha(0xFF6B8F2F, a), 4 * s))
        c.drawCircle(70 * s * math.cos(ang), 70 * s * math.sin(ang) - 20 * s, 9 * s, fill(with_alpha(0xFFE07A1F, a)))
    c.restore()


def counter(c, x, y, val, size, col, a=1.0):
    draw_text(c, f"{int(round(val)):,}".replace(",", "."), x, y, size, with_alpha(col, a), outline=10)


def s_flor(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF2A0F16, 0xFF0D0507)
    snow(c, t, 50, 2, .35)
    if sid == "h":
        poinsettia(c, W / 2 - 120, 1160, 1.45, t, sway=1)
        x = lerp(W + 100, 790, ease_out(clamp(lt / 1.4)))
        K.emoji(c, "🐈", x, 1330, 300, rot=-6 * math.sin(t * 3))
        hc.big(c, "?", W / 2 + 230, 920, 220, GOLD, lt, .4, outline=14)
    elif sid == "s1":
        poinsettia(c, 220, 1000, .7, t)
        k = ease_out(clamp((lt - .3) / (d - .8)))
        counter(c, W / 2 + 120, 1080, 22793 * k, 150, WHITE)
        draw_text(c, "CASOS DE PERSONAS", W / 2 + 120, 1160, 44, 0xCCFFFFFF, shadow=False)
        draw_text(c, "QUE LA TOCARON O COMIERON", W / 2 + 120, 1215, 40, 0xCCFFFFFF, shadow=False)
        r = random.Random(1)
        for i in range(int(180 * k)):  # nube de puntos = casos
            c.drawCircle(r.uniform(90, W - 90), r.uniform(1300, 1680), 6, fill(0xAAFF6B7A))
    elif sid == "s2":
        poinsettia(c, W / 2, 1180, .9, t, a=.35)
        s = K.ease_back(clamp(lt / .4), 2)
        draw_text(c, "MUERTES", W / 2, 960, 70, WHITE)
        draw_text(c, "0", W / 2, 1280, 330 * s, GREEN, outline=14)
        k = ease_out(clamp((lt - 1.2) / .8))
        rect(c, 140, 1380, W - 280, 40, 0x33FFFFFF, 20)
        rect(c, 140, 1380, (W - 280) * .96 * k, 40, GREEN, 20)
        draw_text(c, f"{int(96 * k)} % SIN NINGÚN TRATAMIENTO", W / 2, 1500, 48, WHITE, alpha=k, shadow=False)
    elif sid == "s3":
        poinsettia(c, 300, 1150, 1.0, t)
        K.emoji(c, "🐈", 760, 1250, 260)
        k = ease_out(clamp((lt - .6) / .5))
        rect(c, 560, 900, 420, 140, with_alpha(0xFFFFFFFF, .92 * k), 30)
        draw_text(c, "IRRITA · VÓMITOS", 770, 960, 40, with_alpha(INK, k), shadow=False)
        draw_text(c, "NO MORTAL", 770, 1015, 48, with_alpha(0xFF0A7A3A, k), shadow=False)
    elif sid in ("s4", "cta"):
        lily(c, W / 2 + 200, 1020, 1.1, t)
        K.emoji(c, "🐈", W / 2 - 230, 1260, 240)
        if sid == "s4":
            hc.stamp(c, "PELIGRO: RIÑONES", W / 2, 1520, lt, .9, 84, RED)
        else:
            poinsettia(c, 180, 1020, .55, t)


V4203 = dict(slug="4203_mito_flor_pascua_gato", accent=RED, drone=0.02, scene=s_flor, mood="luz", music=0.035, voices=K.VOICES,
             send="A QUIEN TENGA GATO Y FLOR DE PASCUA", dare=("s1", "MÁNDASELO A QUIEN TIENE GATO", 1840),
             vote=("s3", ("SÍ", "NO"), 1, 1770), rehook=("s4", "ESPERA… LA PELIGROSA ES OTRA"), reveal=("s3", "LA RESPUESTA"),
             sfx=[("s3", .5, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿La flor de Pascua puede matar a tu gato? Vota antes de verlo.",
         cap="¿Esta flor *MATA* a tu gato?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="En Estados Unidos revisaron veintidós mil setecientos casos de personas que la habían tocado o comido.",
         cap="*22.793* casos revisados", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Muertes: cero. Y en el noventa y seis por ciento no hizo falta ningún tratamiento.",
         cap="Muertes: *0*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="¿Y en gatos? Los veterinarios dicen que irrita la boca y puede dar vómitos, pero que su fama de venenosa es exagerada.",
         cap="Irrita, pero *NO ES MORTAL*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="La que sí es peligrosa de verdad para un gato es el lirio: le puede dañar los riñones.",
         cap="Peligroso de verdad: | *EL LIRIO*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien tenga gato y flor de Pascua en casa, y cuéntame en los comentarios si tienes lirios.",
         cap="¿Tienes lirios? | *COMENTA*"),
])


def ov_flor(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s2") and lt > 1.4:
        K.tag(c, W / 2, 1840, "KRENZELOK · AM J EMERG MED · 1996", lt - 1.4, accent=WHITE, size=30)
    if sid in ("s3", "s4") and lt > 1.6:
        K.tag(c, W / 2, 1840, "ASPCA · CENTRO DE TOXICOLOGÍA ANIMAL", lt - 1.6, accent=WHITE, size=30)


# ============================ 4204 uvas: ¿nacieron en 1909?
def grape(c, x, y, r, col=0xFF9BD45A, a=1.0, on=0.0):
    if on > 0:
        K.glow(c, x, y, r * 2.6, GOLD, .6 * on * a)
    c.drawCircle(x, y, r, fill(with_alpha(col, a)))
    c.drawCircle(x - r * .35, y - r * .35, r * .3, fill(with_alpha(0xFFFFFFFF, .45 * a)))


def clockface(c, x, y, R, t, chimes=0, a=1.0):
    c.drawCircle(x, y, R + 26, fill(with_alpha(0xFF2B1D10, a)))
    c.drawCircle(x, y, R, fill(with_alpha(0xFFF4EBD6, a)))
    for k in range(12):
        ang = k * math.pi / 6 - math.pi / 2
        gx, gy = x + (R + 70) * math.cos(ang), y + (R + 70) * math.sin(ang)
        on = 1.0 if k < chimes else 0.0
        grape(c, gx, gy, 34, a=a, on=on)
        c.drawLine(x + R * .85 * math.cos(ang), y + R * .85 * math.sin(ang), x + R * .95 * math.cos(ang), y + R * .95 * math.sin(ang), stroke(with_alpha(INK, a), 8))
    c.drawLine(x, y, x, y - R * .8, stroke(with_alpha(INK, a), 14))
    m = -math.pi / 2 + .02 * math.sin(t * 8)
    c.drawLine(x, y, x + R * .6 * math.cos(m), y + R * .6 * math.sin(m), stroke(with_alpha(INK, a), 18))
    c.drawCircle(x, y, 16, fill(with_alpha(RED, a)))


def newspaper(c, x, y, s, title, date, line, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    rect(c, -330 * s, -230 * s, 660 * s, 460 * s, with_alpha(0xFFEDE3C8, a), 8)
    draw_text(c, title, 0, -150 * s, 52 * s, with_alpha(INK, a), shadow=False)
    c.drawLine(-300 * s, -120 * s, 300 * s, -120 * s, stroke(with_alpha(INK, a), 4))
    draw_text(c, date, 0, -70 * s, 40 * s, with_alpha(0xFF6B4A2A, a), shadow=False)
    draw_text(c, line, 0, 10 * s, 34 * s, with_alpha(INK, a), shadow=False)
    for k in range(4):
        rect(c, -290 * s, (60 + k * 36) * s, 580 * s * (1 - .12 * (k % 2)), 14 * s, with_alpha(0x55000000, a), 6)
    c.restore()


def s_uvas(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF1A1030, 0xFF07050F)
    stars(c, t, 60, 8, 1900, .5)
    if sid == "h":
        ch = int(clamp(lt / 3.2) * 12)
        clockface(c, W / 2, 1180, 250, t, ch)
    elif sid == "s1":
        k = ease_out(clamp(lt / .6))
        for i in range(26):  # montaña de racimos sobrantes
            r = random.Random(i)
            grape(c, W / 2 + r.uniform(-380, 380) * k, 1500 - r.uniform(0, 380) * k * (1 - abs(r.uniform(-1, 1)) * .5), 46, a=k)
        draw_text(c, "ALICANTE · 1909", W / 2, 960, 70, GOLD)
        draw_text(c, "UVA DE SOBRA", W / 2, 1040, 52, WHITE, shadow=False)
    elif sid == "s2":
        s = K.ease_back(clamp(lt / .45), 1.8)
        newspaper(c, W / 2, 1180, 1.25 * s, "LA CORRESPONDENCIA", "1 DE ENERO DE 1896", "LOS MINISTROS, COMIENDO UVAS", rot=-3)
        if lt > 1.0:
            hc.stamp(c, "13 AÑOS ANTES", W / 2, 1560, lt - 1.0, 0.1, 96, RED)
    elif sid == "s3":
        newspaper(c, W / 2 - 60, 1080, .9, "LA CORRESPONDENCIA", "1 DE ENERO DE 1896", "LOS MINISTROS, COMIENDO UVAS", rot=-6, a=.5)
        s = K.ease_back(clamp(lt / .45), 1.8)
        newspaper(c, W / 2 + 40, 1260, 1.15 * s, "EL IMPARCIAL", "29 DE DICIEMBRE DE 1898", "«LAS UVAS DE LA SUERTE»", rot=4)
        K.emoji(c, "🥂", 200, 1640, 120 * clamp((lt - 1.5) / .4))
        K.emoji(c, "🎩", W - 200, 1640, 120 * clamp((lt - 1.7) / .4))
    elif sid == "s4":
        # racimo colgado de la parra que se tapa con una bolsa de papel (se sigue viendo el racimo a través)
        c.drawLine(120, 860, W - 120, 860, stroke(0xFF5A3A1E, 18))
        c.drawLine(W / 2, 860, W / 2, 960, stroke(0xFF3E6B2A, 10))
        sw = 14 * math.sin(t * 1.5)
        for i in range(15):
            row = int((math.sqrt(8 * i + 1) - 1) / 2); col = i - row * (row + 1) // 2
            n = 5 - row
            grape(c, W / 2 + sw + (col - row / 2) * 78, 990 + (4 - row) * 70, 42)
        k = ease_io(clamp((lt - .6) / 1.0))
        if k > 0:
            top = 930; hgt = 420 * k
            bag = skia.Path(); bag.moveTo(W / 2 - 60 + sw, top); bag.lineTo(W / 2 + 60 + sw, top)
            bag.lineTo(W / 2 + 250 + sw, top + hgt); bag.lineTo(W / 2 - 250 + sw, top + hgt); bag.close()
            c.drawPath(bag, fill(with_alpha(0xFFE2C48F, .82)))
            for f in range(5):
                xx = W / 2 + sw + (f - 2) * 90 * k
                c.drawLine(W / 2 + sw + (f - 2) * 20, top, xx, top + hgt, stroke(with_alpha(0xFFB8925A, .7), 4))
            c.drawLine(W / 2 - 64 + sw, top + 10, W / 2 + 64 + sw, top + 10, stroke(0xFFB8925A, 10))
            if k > .6:
                draw_text(c, "BOLSA DE PAPEL", W / 2 + sw, top + hgt * .62, 50, 0xFF5A3A1E, shadow=False, alpha=clamp((k - .6) / .3))
        draw_text(c, "VINALOPÓ · ALICANTE", W / 2, 1480, 56, GOLD)
        draw_text(c, "UVA HASTA ENERO", W / 2, 1560, 46, WHITE, shadow=False)
    else:  # cta: el reloj otra vez, con las 12
        clockface(c, W / 2, 900, 170, t, 12, a=.9)
        for j, txt in enumerate(["CON PEPITAS", "SIN PEPITAS"]):
            x = W / 2 + (j * 2 - 1) * 240
            rect(c, x - 220, 1580, 440, 110, with_alpha(GREEN if j else GOLD, .9), 55)
            draw_text(c, txt, x, 1653, 50, INK, shadow=False)


V4204 = dict(slug="4204_uvas_antes_de_1909", accent=GOLD, drone=0.02, scene=s_uvas, mood="luz", music=0.035, voices=K.VOICES,
             send="A QUIEN SE ATRAGANTA CON LAS UVAS", dare=("s1", "MÁNDASELO A TU CUÑADO", 1840),
             vote=("s2", ("1909", "ANTES"), 1, 1770), rehook=("s4", "¿Y POR QUÉ HAY UVA EN INVIERNO?"), reveal=("s2", "LA RESPUESTA"),
             sfx=[("h", .4, "bell", .14), ("s2", .5, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Desde cuándo comemos las uvas en Nochevieja? Casi todos dicen que desde mil novecientos nueve.",
         cap="¿Las uvas nacieron en *1909*?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="La historia famosa: ese año, Alicante tenía uva de sobra y la promocionó para Nochevieja.",
         cap="La versión famosa: | *UVA DE SOBRA*", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Pero en mil ochocientos noventa y seis, un periódico de Madrid ya contaba que los ministros recibieron el año comiendo uvas.",
         cap="*1896*: | los ministros ya las comían", hold=0.35),
    dict(id="s3", who="nar", cut=True, say="Y en mil ochocientos noventa y ocho ya se anunciaban las uvas de la suerte.",
         cap="*1898*: «las uvas | de la suerte»", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="¿Y cómo hay uvas en pleno invierno? Gracias a un truco del Vinalopó: tapar cada racimo con una bolsa de papel.",
         cap="El truco: | *BOLSAS DE PAPEL*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien se atraganta con las uvas, y comenta: ¿con pepitas o sin?",
         cap="¿Con o sin *PEPITAS*?"),
])


def ov_uvas(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > 1.6:
        K.tag(c, W / 2, 1840, "LA CORRESPONDENCIA DE ESPAÑA · 1/1/1896", lt - 1.6, accent=WHITE, size=28)
    if sid == "s3" and lt > 1.4:
        K.tag(c, W / 2, 1840, "EL IMPARCIAL · 29/12/1898", lt - 1.4, accent=WHITE, size=30)


VIDEOS = {"4201": V4201, "4202": V4202, "4203": V4203, "4204": V4204}
OVS = {"4201": ov_sleep, "4202": ov_truce, "4203": ov_flor, "4204": ov_uvas}


def make_scene(k, V):
    def scene(c, t, P):
        V["scene"](c, t, P, V)
        OVS[k](c, t, P)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        keys = list(VIDEOS) if len(sys.argv) < 3 else sys.argv[2].split(",")
        for k in keys:
            V = VIDEOS[k]; vo = V.get("voices", {}).get("nar")
            print(k, check_voice.check(V['segs'], speed=vo[1] if vo else 1.1, voice=vo[0] if vo else None), flush=True)
        raise SystemExit
    if arg == "dur":
        for k, V in VIDEOS.items():
            P = K.plan(V); print(k, round(P["total"], 1), {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    keys = list(VIDEOS) if arg == "all" else arg.split(",")
    pv = "auto" if len(sys.argv) > 2 else None
    for k in keys:
        K.run(VIDEOS[k], make_scene(k, VIDEOS[k]), OUT, preview=pv)
