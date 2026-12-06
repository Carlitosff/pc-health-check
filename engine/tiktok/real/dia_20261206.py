"""Producción 06/12/2026 — RETO 10.000, día 7. Todo 2D (el 3D hunde vistas, AVISO 27/11). Voz: core.VOICES (= supertonicR:5, ganadora del A/B).
MEJORA DEL DÍA (motor v47): `V['vote']` admite 3 opciones (botones '1','2','3') → formato 'DOS VERDADES Y UNA MENTIRA' con voto desde el frame 0.
  4401 EXPLOTAR · RANKING TOP 5 (4,16 envíos/1k ayer, 6 envíos, el mejor vídeo): '¿qué animal vive MÁS años?' (Live Science 'longest-living animals'):
       tortuga Jonathan >190 (estimado) · pez de roca de ojos ásperos 205 (WDFW) · ballena de Groenlandia 211 (George et al. 1999) ·
       tiburón de Groenlandia ~392 (Nielsen, Science 2016) · almeja Ming 507 (Islandia 2006, nacida en 1499; Cervantes 1547). Persona más longeva 122.
  4402 EXPLORAR · STORYTIME REAL con giro (formato más antiguo sin repetir: 30/11): Sodeto (Huesca), Gordo del 22/12/2011: ~250 vecinos, ~70 casas
       con décimos vendidos puerta a puerta por la asociación de amas de casa; a Costis Mitsotakis (cineasta griego) no le llamaron (HuffPost/NYT 2012);
       después hizo un documental sobre el pueblo (Greek Reporter 22/12/2014).
  4403 EXPLOTAR · MITO DE NAVIDAD con voto (Coca-Cola 1,63/1k ayer): '¿los renos de Papá Noel son chicos?' → probablemente NO. ADF&G vía Snopes:
       machos sueltan las astas 'late November to mid-December'; hembras 'until after they give birth in the spring'; Live Science (Perry Barboza, UAF).
       Matiz de Greg Finstad (UAF): podrían ser machos castrados → el guion dice 'lo más probable'.
  4404 EXPLORAR · DOS VERDADES Y UNA MENTIRA (formato nuevo): 1 Jingle Bells, 1ª canción en el espacio (Gemini 6-A, 16/12/1965, armónica y cascabeles;
       Smithsonian) · 2 MENTIRA: la Lotería de Navidad empezó en 1950 (primer sorteo: Cádiz, 1812) · 3 Japón cena KFC en Navidad (campaña de 1974)."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow, moon
from dia_20261205 import stick, santa
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; TEAL = 0xFF2DD4BF


# ============================ 4401 ranking: ¿qué animal vive MÁS años?
def clam(c, x, y, s, a=1.0, t=0.0):
    sh = with_alpha(0xFFD9C3A0, a); dk = with_alpha(0xFF8C7457, a)
    p = skia.Path(); p.moveTo(x - 100 * s, y + 20 * s); p.cubicTo(x - 100 * s, y - 90 * s, x + 100 * s, y - 90 * s, x + 100 * s, y + 20 * s); p.close()
    c.drawPath(p, fill(sh))
    for k in range(1, 5):  # anillos de crecimiento (así se le contó la edad)
        r = k * 22 * s
        c.drawArc(skia.Rect.MakeXYWH(x - r, y + 20 * s - r * .9, 2 * r, 1.8 * r), 200, 140, False, stroke(dk, 3 * s))
    c.drawOval(skia.Rect.MakeXYWH(x - 100 * s, y + 8 * s, 200 * s, 34 * s), fill(with_alpha(0xFFB9A07C, a)))
    c.drawCircle(x, y - 62 * s, 10 * s, fill(dk))


RANK = [(5, "🐢", "TORTUGA JONATHAN", 190, "+190 años"), (4, "🐟", "PEZ DE ROCA", 205, "205 años"), (3, "🐋", "BALLENA DE GROENLANDIA", 211, "211 años"),
        (2, "🦈", "TIBURÓN DE GROENLANDIA", 392, "~400 años"), (1, "ALM", "ALMEJA «MING»", 507, "507 años")]
assert [r[3] for r in RANK] == sorted(r[3] for r in RANK)
assert 2006 - 507 == 1499 and 1499 < 1547  # Ming nació antes que Cervantes
MAXY = 520


def beast(c, em, x, y, size, a=1.0, t=0.0):
    if em == "ALM":
        clam(c, x, y, size / 220, a, t)
    else:
        K.emoji(c, em, x, y, size, alpha=a)


def reveal_at(sid, lt, d):
    if sid == "h":
        return 0, None
    if sid == "s1":
        return 1, lt - .6
    if sid == "s2":
        return (2, lt - .6) if lt < d * .5 else (3, lt - d * .5)
    if sid == "s3":
        return 4, lt - .6
    if sid == "s4":
        return 5, lt - .6
    return 5, 9


def s_old(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF06263A, 0xFF020A12)
    for i in range(40):  # burbujas del fondo del mar
        r = random.Random(i)
        x = r.uniform(40, W - 40); sp = r.uniform(40, 110)
        y = H - ((t * sp + r.uniform(0, H)) % (H + 100))
        c.drawCircle(x + 8 * math.sin(t * 2 + i), y, r.uniform(3, 9), stroke(0x44FFFFFF, 2))
    n, la = reveal_at(sid, lt, d)
    for i, (pos, em, name, yrs, lab) in enumerate(RANK if sid != "h" else []):
        y = 860 + (pos - 1) * 150
        shown = i < n
        rect(c, 60, y - 62, W - 120, 124, 0x22FFFFFF if not shown else 0x3DFFFFFF, 24)
        draw_text(c, f"{pos}", 115, y + 22, 64, GOLD if pos == 1 else WHITE)
        if shown:
            k = 1.0 if (i < n - 1 or la is None) else ease_out(clamp(la / .5))
            beast(c, em, 230, y, 96 * (.5 + .5 * k), k, t)
            draw_text(c, name, 310, y - 10, 36, WHITE, align="left", shadow=False)
            rect(c, 310, y + 18, W - 560, 20, 0x33FFFFFF, 10)
            rect(c, 310, y + 18, max(12, (W - 560) * yrs / MAXY * k), 20, TEAL if pos > 1 else GOLD, 10)
            draw_text(c, lab, W - 90, y + 30, 40, GOLD if pos == 1 else TEAL, align="right", shadow=False)
        else:
            draw_text(c, "?", 230, y + 22, 72, 0x66FFFFFF, shadow=False)
    if sid != "h" and n >= 1:
        draw_text(c, "AÑOS DE VIDA (EL MÁS VIEJO CONOCIDO)", W / 2, 1650, 30, 0x99FFFFFF, shadow=False)
    if la is not None and 0 <= la < 1.6 and n > 0:
        pos, em, name, yrs, lab = RANK[n - 1]
        a = 1 - ease_io((la - 1.0) / .6)
        s = K.ease_back(clamp(la / .35), 2.2)
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .55 * a)))
        K.glow(c, W / 2, 1180, 300, GOLD if pos == 1 else TEAL, .7 * a)
        beast(c, em, W / 2, 1150, 380 * s, a, t)
        draw_text(c, lab, W / 2, 1450, 120 * s, GOLD if pos == 1 else TEAL, alpha=a, outline=12)
    if sid == "h":
        # frame 0: tarta con 507 velas (contador que sube) y la almeja delante
        cx, cy = W / 2, 1180
        K.glow(c, cx, cy, 380, GOLD, .5)
        rect(c, cx - 300, cy - 40, 600, 260, 0xFFF4D7E6, 40)
        rect(c, cx - 300, cy - 40, 600, 60, 0xFFFFFFFF, 30)
        for j in range(15):
            x = cx - 260 + j * 37
            c.drawLine(x, cy - 40, x, cy - 120, stroke(0xFFFF8FB1, 10))
            fl = 1 + .2 * math.sin(t * 12 + j)
            c.drawOval(skia.Rect.MakeXYWH(x - 9, cy - 160 - 10 * fl, 18, 30 * fl), fill(0xFFFFC23A))
        draw_text(c, "507", cx, cy + 150, 170 * (1 + .04 * math.sin(t * 6)), GOLD, outline=12)
        draw_text(c, "¿AÑOS?", cx, cy + 330, 80, WHITE)
    if sid == "cta":
        a = ease_out(clamp(lt / .5))
        rect(c, 120, 1580, W - 240, 120, with_alpha(0xFF0F3A4A, a), 30)
        draw_text(c, "PERSONA MÁS LONGEVA: 122", W / 2, 1660, 46, with_alpha(WHITE, a), shadow=False)


V4401 = dict(slug="4401_top5_vive_mas", accent=GOLD, drone=0.02, scene=s_old, mood="misterio", music=0.035, voices=K.VOICES,
             send="A TU ABUELO (AÚN ES UN CHAVAL)", dare=("s2", "MÁNDASELO A TU ABUELO", 1840),
             rehook=("s3", "EL Nº 2 NADA EN EL HIELO"), reveal=("s4", "EL Nº 1"),
             sfx=[("s1", .6, "click", .2), ("s2", .6, "click", .2), ("s3", .6, "click", .2), ("s4", .6, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Qué animal vive más años? El número uno nació antes que Cervantes.",
         cap="¿Qué animal vive *MÁS AÑOS*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Cinco: Jonathan, una tortuga gigante de más de ciento noventa.",
         cap="5. Tortuga Jonathan: | *+190 años*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Cuatro, un pez de roca, con doscientos cinco. Tres, la ballena de Groenlandia, doscientos once.",
         cap="3. Ballena de Groenlandia: | *211 años*", hold=0.25),
    dict(id="s3", who="nar", cut=True, say="El número dos es el tiburón de Groenlandia: encontraron uno de casi cuatrocientos años.",
         cap="2. *TIBURÓN*: | casi 400 años", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Y el número uno es una almeja de Islandia, de quinientos siete años. La llamaron Ming.",
         cap="1. *UNA ALMEJA*: | 507 años", hold=0.35),
    dict(id="cta", who="nar", cut=True, say="La persona más longeva llegó a ciento veintidós. Mándaselo a tu abuelo: aún es un chaval.",
         cap="Mándaselo a tu *ABUELO*"),
])


def ov_old(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s3",) and lt > 1.6:
        K.tag(c, W / 2, 1840, "NIELSEN ET AL. · SCIENCE · 2016", lt - 1.6, accent=WHITE, size=28)
    if sid in ("s4",) and lt > 1.6:
        K.tag(c, W / 2, 1840, "ISLANDIA 2006 · NACIÓ EN 1499 · LIVE SCIENCE", lt - 1.6, accent=WHITE, size=28)


# ============================ 4402 STORYTIME: el pueblo al que le tocó el Gordo… menos a uno
HOUSES = 7
LEFT_OUT = 4  # la casa de Costis
HX = [90 + i * 150 for i in range(HOUSES)]
HY = 1380


def house(c, x, y, lit, t, gold=0.0, dim=1.0, glow_k=0.0):
    body = with_alpha(lerp_col(0xFF4A3B54, 0xFF6B5560, dim), 1)
    c.drawRect(skia.Rect.MakeXYWH(x - 62, y - 130, 124, 130), fill(body))
    roof = skia.Path(); roof.moveTo(x - 76, y - 128); roof.lineTo(x, y - 200); roof.lineTo(x + 76, y - 128); roof.close()
    c.drawPath(roof, fill(0xFF8A3B2E))
    win = 0xFF1A1A26 if not lit else (0xFFFFD27A if gold <= 0 else lerp_col(0xFFFFD27A, 0xFFFFC23A, gold))
    for dx in (-32, 32):
        c.drawRect(skia.Rect.MakeXYWH(x + dx - 18, y - 100, 36, 36), fill(win))
    c.drawRect(skia.Rect.MakeXYWH(x - 18, y - 56, 36, 56), fill(0xFF2B1D12))
    if glow_k > 0:
        K.glow(c, x, y - 90, 150, GOLD, .6 * glow_k)


def lerp_col(a, b, k):
    k = clamp(k)
    ch = lambda col, s: (col >> s) & 255
    return (255 << 24) | sum(int(lerp(ch(a, s), ch(b, s), k)) << s for s in (16, 8, 0))


def ticket(c, x, y, s, a=1.0, rot=0.0, num="GORDO"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -110, -55, 220, 110, with_alpha(0xFFF2E6C4, a), 10)
    c.drawRect(skia.Rect.MakeXYWH(-110, -55, 40, 110), fill(with_alpha(0xFF9A2E2E, a)))
    draw_text(c, num, 20, 18, 46, with_alpha(INK, a), shadow=False)
    c.restore()


def s_pueblo(c, t, P, V):
    sid, lt, d = seg(P, t)
    night = sid in ("h", "s1", "s2")
    vgrad(c, 0xFF0B1633 if night else 0xFF1B2D5E, 0xFF1A1030)
    stars(c, t, 60, 4, 1000, .7)
    c.drawRect(skia.Rect.MakeXYWH(0, HY, W, H - HY), fill(0xFF2E2433))
    # montes de Huesca al fondo
    p = skia.Path(); p.moveTo(0, HY - 220)
    for i in range(9):
        p.lineTo(i * 140 + 70, HY - 300 + (i % 2) * 90)
    p.lineTo(W, HY - 200); p.lineTo(W, HY); p.lineTo(0, HY); p.close()
    c.drawPath(p, fill(0xFF22284A))
    if sid == "h":
        for i, x in enumerate(HX):
            out = i == LEFT_OUT
            house(c, x, HY, not out, t, gold=1, glow_k=0 if out else .6 + .4 * math.sin(t * 3 + i))
            if not out:
                K.emoji(c, "🎉", x, HY - 260 + 10 * math.sin(t * 4 + i), 70)
        x = HX[LEFT_OUT]
        K.emoji(c, "😐", x, HY - 270, 90)
        c.drawCircle(x, HY - 120, 120, stroke(with_alpha(RED, .7 + .3 * math.sin(t * 6)), 10))
        draw_text(c, "¿Y ÉL?", x, HY + 140, 74, GOLD)
    elif sid == "s1":
        for i, x in enumerate(HX):
            house(c, x, HY, True, t)
        # vecina vendiendo puerta a puerta
        k = ease_io(lt / max(1, d - .4))
        vx = lerp(HX[0] - 40, HX[3] + 40, k)
        stick(c, vx, HY + 260, .9, t, mic=False)
        ticket(c, vx + 70, HY + 60, .5, 1, -10)
        draw_text(c, "SODETO · HUESCA", W / 2, 820, 64, GOLD)
        draw_text(c, "≈250 VECINOS", W / 2, 900, 48, WHITE)
    elif sid == "s2":
        for i, x in enumerate(HX):
            house(c, x, HY, True, t, dim=.4 if i != LEFT_OUT else 1)
        k = ease_io(lt / max(1, d - .4))
        vx = lerp(HX[3] + 40, HX[6] + 40, k)
        stick(c, vx, HY + 260, .9, t, mic=False)
        x = HX[LEFT_OUT]
        c.drawCircle(x, HY - 110, 115, stroke(RED, 9))
        draw_text(c, "NO LLAMARON", x, HY - 270, 46, RED)
        draw_text(c, "COSTIS", W / 2, 820, 80, GOLD)
        draw_text(c, "CINEASTA GRIEGO", W / 2, 900, 50, WHITE)
    elif sid == "s3":
        # 22 de diciembre: bombo y confeti, todas las casas se doran menos una
        draw_text(c, "22 DIC 2011", W / 2, 800, 80, GOLD)
        ticket(c, W / 2, 980, 1.8 + .06 * math.sin(t * 5), 1, 4 * math.sin(t * 2))
        for i, x in enumerate(HX):
            out = i == LEFT_OUT
            g = ease_out(clamp((lt - .8 - .18 * i) / .4))
            house(c, x, HY, True, t, gold=0 if out else g, glow_k=0 if out else g)
            if not out and g > .5:
                K.emoji(c, "💰", x, HY - 250 - 30 * g, 60, alpha=g)
        r = random.Random(3)
        for j in range(70):
            x = r.uniform(0, W); sp = r.uniform(200, 420)
            y = (r.uniform(-H, 0) + lt * sp) % H
            col = [GOLD, RED, CYAN, GREEN][j % 4]
            c.save(); c.translate(x, y); c.rotate(t * 200 + j * 20)
            c.drawRect(skia.Rect.MakeXYWH(-7, -4, 14, 8), fill(col)); c.restore()
        draw_text(c, "≈70 CASAS PREMIADAS", W / 2, HY + 160, 54, WHITE)
    else:
        # s4 / cta: la única casa apagada y Costis con una cámara
        for i, x in enumerate(HX):
            out = i == LEFT_OUT
            house(c, x, HY, True, t, gold=0 if out else 1, glow_k=0 if out else .4)
        x = HX[LEFT_OUT]
        stick(c, x, HY + 300, .9, t, mic=False)
        rect(c, x + 40, HY + 50, 90, 60, 0xFF222222, 10)  # cámara
        c.drawCircle(x + 140, HY + 80, 22, fill(0xFF555555))
        if sid == "s4":
            k = ease_out(clamp((lt - 1.2) / .5))
            rect(c, 120, 780, W - 240, 220, with_alpha(0xEE0B0D14, k), 30)
            draw_text(c, "HIZO UN", W / 2, 870, 54, with_alpha(WHITE, k), shadow=False)
            draw_text(c, "DOCUMENTAL", W / 2, 960, 84, with_alpha(GOLD, k), shadow=False)
            if (t * 2) % 1 < .5:
                c.drawCircle(x + 70, HY + 30, 9, fill(RED))


V4402 = dict(slug="4402_pueblo_gordo_menos_uno", accent=GOLD, drone=0.02, scene=s_pueblo, mood="misterio", music=0.035, voices=K.VOICES,
             send="A QUIEN NUNCA COMPRA LOTERÍA", dare=("s2", "MÁNDASELO A QUIEN NO JUEGA", 1840),
             rehook=("s3", "Y ENTONCES SALIÓ EL GORDO"), reveal=("s4", "LO QUE HIZO ÉL"),
             sfx=[("s3", .6, "bell", .2)], segs=[
    dict(id="h", who="nar", say="A casi todo este pueblo le tocó el Gordo. A todos, menos a uno.",
         cap="Les tocó a todos *MENOS A UNO*", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Sodeto, un pueblo de Huesca, en el año dos mil once. Las amas de casa vendían lotería puerta por puerta.",
         cap="Lotería | *PUERTA POR PUERTA*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Pero en una casa no llamaron. La de Costis, un cineasta griego que vivía allí.",
         cap="En su casa | *NO LLAMARON*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="El veintidós de diciembre salió el Gordo, y lo llevaban unas setenta casas del pueblo.",
         cap="*EL GORDO* | en unas 70 casas", hold=0.35),
    dict(id="s4", who="nar", cut=True, say="Él se quedó sin nada. ¿Y sabes qué hizo? Un documental sobre el pueblo.",
         cap="Hizo un *DOCUMENTAL*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien nunca compra lotería, y comenta: ¿tú te habrías enfadado?",
         cap="¿Te habrías *ENFADADO*? | *COMENTA*"),
])


def ov_pueblo(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s3" and lt > 2.0:
        K.tag(c, W / 2, 1840, "GORDO 2011 · HUFFPOST / NYT · FEB 2012", lt - 2.0, accent=WHITE, size=28)
    if sid == "s4" and lt > 2.4:
        K.tag(c, W / 2, 1840, "GREEK REPORTER · 22/12/2014", lt - 2.4, accent=WHITE, size=28)


# ============================ 4403 MITO: ¿los renos de Papá Noel son chicos?
def reindeer(c, x, y, s, t, antlers=1.0, fall=0.0, nose=True, a=1.0, step=0.0):
    col = with_alpha(0xFF8B5A3C, a); lt_ = with_alpha(0xFFE8D2B0, a); ant = with_alpha(0xFFD8C7A2, a)
    c.drawOval(skia.Rect.MakeXYWH(x - 120 * s, y - 150 * s, 240 * s, 110 * s), fill(col))
    c.drawOval(skia.Rect.MakeXYWH(x - 60 * s, y - 110 * s, 140 * s, 60 * s), fill(lt_))
    for k, dx in enumerate((-90, -55, 60, 95)):
        sw = 14 * s * math.sin(step + k * math.pi / 2)
        c.drawLine(x + dx * s, y - 60 * s, x + dx * s + sw, y, stroke(col, 18 * s))
    # cuello y cabeza (mira a la derecha)
    c.drawLine(x + 90 * s, y - 120 * s, x + 140 * s, y - 220 * s, stroke(col, 40 * s))
    hx, hy = x + 160 * s, y - 235 * s
    c.drawOval(skia.Rect.MakeXYWH(hx - 40 * s, hy - 32 * s, 110 * s, 60 * s), fill(col))
    c.drawCircle(hx + 5 * s, hy - 8 * s, 6 * s, fill(with_alpha(INK, a)))
    if nose:
        c.drawCircle(hx + 72 * s, hy + 4 * s, 14 * s, fill(with_alpha(0xFFFF3B3B, a)))
    if antlers > 0:
        oy = 260 * s * fall * fall; rot = 40 * fall
        for side in (-1, 1):
            c.save(); c.translate(hx - 5 * s + side * 12 * s, hy - 28 * s + oy); c.rotate(rot * side)
            aa = with_alpha(ant, antlers)
            p = skia.Path(); p.moveTo(0, 0); p.cubicTo(-30 * s * side, -60 * s, -10 * s * side, -110 * s, -50 * s * side, -150 * s)
            c.drawPath(p, stroke(aa, 10 * s))
            for (px, py, qx, qy) in ((-16, -60, 20, -95), (-25, -100, 8, -140), (-40, -125, -80, -150)):
                c.drawLine(px * s * side, py * s, qx * s * side, qy * s, stroke(aa, 8 * s))
            c.restore()


def cal(c, x, y, month, day, k=1.0):
    rect(c, x - 110, y - 120, 220, 240, with_alpha(0xFFFFFFFF, k), 22)
    c.drawRect(skia.Rect.MakeXYWH(x - 110, y - 120, 220, 70), fill(with_alpha(RED, k)))
    draw_text(c, month, x, y - 70, 40, with_alpha(WHITE, k), shadow=False)
    draw_text(c, str(day), x, y + 70, 110, with_alpha(INK, k), shadow=False)


def s_renos(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0D1B3D, 0xFF050914)
    snow(c, t, 110, 5, .7)
    c.drawRect(skia.Rect.MakeXYWH(0, 1420, W, H - 1420), fill(0xFFE9F1FA))
    if sid == "h":
        santa(c, 170, 1380, .95, t)
        reindeer(c, 600, 1420, 1.45, t, step=t * 6)
        K.emoji(c, "♂️", 420, 820 + 10 * math.sin(t * 4), 150)
        K.emoji(c, "♀️", 760, 820 - 10 * math.sin(t * 4), 150)
        draw_text(c, "?", W / 2 + 10, 860, 130, GOLD)
    elif sid == "s1":
        # macho y hembra con cuernos: el macho los pierde
        f = ease_io((lt - 1.6) / 1.2)
        reindeer(c, 230, 1420, 1.2, t, fall=f, nose=False)
        reindeer(c, 680, 1420, 1.05, t, nose=False)
        draw_text(c, "MACHO", 300, 1530, 54, CYAN, shadow=False)
        draw_text(c, "HEMBRA", 760, 1530, 54, 0xFFFF8FB1, shadow=False)
    elif sid == "s2":
        days = [("NOV", 25), ("DIC", 1), ("DIC", 8), ("DIC", 15)]
        i = min(3, int(lt / max(.4, d / 4)))
        cal(c, W / 2 + 300, 860, *days[i])
        reindeer(c, W / 2 - 170, 1420, 1.5, t, fall=ease_io(lt / max(1, d - .3)), nose=False)
        K.emoji(c, "🍂", 150, 1150, 90)
    elif sid == "s3":
        cal(c, W / 2 - 300, 860, "MAR", 21, ease_out(clamp(lt / .4)))
        K.emoji(c, "🌸", W / 2 + 280, 860, 150)
        reindeer(c, W / 2 - 170, 1420, 1.5, t, nose=False)
        draw_text(c, "HEMBRA", W / 2 - 40, 1530, 54, 0xFFFF8FB1, shadow=False)
    elif sid == "s4":
        cal(c, W / 2, 900, "DIC", 24, 1)
        santa(c, 180, 1330, .7, t)
        for j in range(3):
            reindeer(c, 440 + j * 230, 1400, .8, t, nose=(j == 2), step=t * 6 + j)
        k = ease_out(clamp((lt - 1.5) / .4))
        for j in range(3):
            K.emoji(c, "♀️", 440 + j * 230 + 130, 1060, 100 * k, alpha=k)
    else:
        for j in range(3):
            reindeer(c, 200 + j * 300, 1400, .85, t, nose=(j == 1), step=t * 6 + j)


V4403 = dict(slug="4403_mito_renos_chicas", accent=RED, drone=0.02, scene=s_renos, mood="luz", music=0.035, voices=K.VOICES,
             send="A QUIEN TIRA DEL CARRO EN CASA", dare=("s1", "MÁNDASELO A TU AMIGA", 1840),
             vote=("s3", ("SÍ", "NO"), 1, 1770), rehook=("s3", "PERO ELLAS NO"), reveal=("s4", "EN NOCHEBUENA"),
             sfx=[("s1", 1.8, "click", .2), ("s4", 1.5, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Los renos de Papá Noel son chicos? Vota antes de verlo.",
         cap="¿Los renos son *CHICOS*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Los renos tienen cuernos, machos y hembras. Pero los machos los pierden al llegar el invierno.",
         cap="Los machos | *LOS PIERDEN*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Normalmente, entre finales de noviembre y mediados de diciembre.",
         cap="Se les caen | en *DICIEMBRE*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Las hembras, en cambio, los mantienen hasta la primavera.",
         cap="Ellas los tienen | hasta *PRIMAVERA*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Así que si en Nochebuena llevan cuernos, lo más probable es que sean hembras. Rudolf incluido.",
         cap="Lo más probable: | *SON HEMBRAS*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien siempre tira del carro en tu casa.",
         cap="Mándaselo a quien | *TIRA DEL CARRO*"),
])


def ov_renos(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > 1.0:
        K.tag(c, W / 2, 1840, "ALASKA DEPT. OF FISH AND GAME · VÍA SNOPES", lt - 1.0, accent=WHITE, size=26)
    if sid == "s4" and lt > 2.4:
        K.tag(c, W / 2, 1840, "UNIVERSIDAD DE ALASKA FAIRBANKS", lt - 2.4, accent=WHITE, size=28)


# ============================ 4404 DOS VERDADES Y UNA MENTIRA (Navidad)
CARDS = [("🚀", "JINGLE BELLS", "1ª canción que sonó", "en el ESPACIO", CYAN),
         ("🎟️", "LOTERÍA DE NAVIDAD", "el primer sorteo", "fue en 1950", GOLD),
         ("🍗", "EN JAPÓN", "en Navidad se cena", "pollo de KFC", 0xFFFF8F5A)]
LIE = 1
assert 1812 < 1950  # la mentira: el primer sorteo fue en Cádiz, 1812


def tcard(c, i, x, y, w, h, t, k=1.0, state=None, big=False):
    if k <= 0:
        return
    em, title, l1, l2, col = CARDS[i]
    s = .7 + .3 * K.ease_back(clamp(k), 1.6)
    c.save(); c.translate(x, y); c.scale(s, s)
    bg = 0xFF141A2E
    if state == "lie":
        bg = 0xFF5A1620
    elif state == "true":
        bg = 0xFF123A2A
    rect(c, -w / 2, -h / 2, w, h, with_alpha(bg, k), 26)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 26, 26), stroke(with_alpha(col, k), 6))
    draw_text(c, str(i + 1), -w / 2 + 60, 30, 96, with_alpha(col, k), shadow=False)
    fs = 52 if big else 46
    draw_text(c, title, 20, -h / 2 + 75, fs, with_alpha(WHITE, k), shadow=False)
    draw_text(c, l1, 20, -h / 2 + 75 + fs * 1.15, fs * .78, with_alpha(0xCCFFFFFF, k), shadow=False)
    draw_text(c, l2, 20, -h / 2 + 75 + fs * 2.3, fs * .95, with_alpha(col, k), shadow=False)
    if state is None:
        K.emoji(c, em, w / 2 - 75, 0, 90, alpha=k)
    else:
        c.save(); c.translate(w / 2 - 120, -h / 2 + 30); c.rotate(-10)
        lab, cc = ("MENTIRA", RED) if state == "lie" else ("VERDAD", GREEN)
        rect(c, -110, -34, 220, 68, with_alpha(cc, k), 14)
        draw_text(c, lab, 0, 16, 40, with_alpha(WHITE, k), shadow=False)
        c.restore()
    c.restore()


def s_lie(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF1A0B2E, 0xFF07040F)
    snow(c, t, 70, 9, .5)
    ys = [860, 1130, 1400]
    if sid == "h":
        for i in range(3):
            tcard(c, i, W / 2 + 10 * math.sin(t * 2 + i), ys[i], 860, 250, t, 1)
    elif sid in ("s1", "s2", "s3"):
        cur = int(sid[1]) - 1
        for i in range(3):
            if i < cur:
                tcard(c, i, W / 2, ys[i], 860, 250, t, .45)
            elif i == cur:
                tcard(c, i, W / 2, ys[i], 860, 250, t, ease_out(clamp(lt / .4)), big=True)
    elif sid == "s4":
        for i in range(3):
            st = "lie" if i == LIE else None
            tcard(c, i, W / 2, ys[i], 860, 250, t, 1 if i == LIE else .35, state=st)
        k = ease_out(clamp((lt - 1.4) / .5))
        rect(c, 140, 1560, W - 280, 110, with_alpha(0xEE0B0D14, k), 26)
        draw_text(c, "PRIMER SORTEO: CÁDIZ, 1812", W / 2, 1632, 44, with_alpha(GOLD, k), shadow=False)
    elif sid == "s5":
        for i in range(3):
            tcard(c, i, W / 2, ys[i], 860, 250, t, 1 if i != LIE else .35, state="lie" if i == LIE else "true")
    else:
        tcard(c, LIE, W / 2, 900, 860, 250, t, 1, state="lie")
        K.emoji(c, "🤔", W / 2, 1650 + 8 * math.sin(t * 3), 120)


V4404 = dict(slug="4404_dos_verdades_una_mentira", accent=GOLD, drone=0.02, scene=s_lie, mood="misterio", music=0.035, voices=K.VOICES,
             send="AL QUE SE CREE EXPERTO EN NAVIDAD", dare=("s2", "RETA A UN AMIGO", 1840),
             vote=("s4", ("1", "2", "3"), LIE, 1770), rehook=("s3", "¿YA LA TIENES?"), reveal=("s4", "LA MENTIRA"),
             sfx=[("s4", .4, "bell", .18)], segs=[
    dict(id="h", who="nar", say="Una de estas tres cosas es mentira. ¿Sabes cuál?",
         cap="Una es *MENTIRA*", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Uno: Jingle Bells fue la primera canción que sonó en el espacio.",
         cap="1. Jingle Bells, | en el *ESPACIO*", hold=0.15),
    dict(id="s2", who="nar", cut=True, say="Dos: la lotería de Navidad empezó en mil novecientos cincuenta.",
         cap="2. Lotería: | desde *1950*", hold=0.15),
    dict(id="s3", who="nar", cut=True, say="Tres: en Japón, mucha gente cena pollo frito de KFC en Navidad.",
         cap="3. Japón: | *POLLO DE KFC*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="La mentira es la dos. El primer sorteo fue en Cádiz, en mil ochocientos doce.",
         cap="Mentira: | la *DOS*", hold=0.3),
    dict(id="s5", who="nar", cut=True, say="Jingle Bells la tocaron dos astronautas, en mil novecientos sesenta y cinco.",
         cap="1965: | *ARMÓNICA EN EL ESPACIO*", hold=0.25),
    dict(id="cta", who="nar", cut=True, say="¿Acertaste? Mándaselo al que se cree experto en Navidad.",
         cap="Mándaselo al | *EXPERTO EN NAVIDAD*"),
])


def ov_lie(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s5" and lt > .8:
        K.tag(c, W / 2, 1840, "GEMINI 6-A · 16/12/1965 · SMITHSONIAN", lt - .8, accent=WHITE, size=28)


VIDEOS = {"4401": V4401, "4402": V4402, "4403": V4403, "4404": V4404}
OVS = {"4401": ov_old, "4402": ov_pueblo, "4403": ov_renos, "4404": ov_lie}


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
            P = K.plan(V); tot = P["total"]
            print(k, round(tot, 1), "AVISO: >28 s, recorta" if tot > 28 else "ok", {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    keys = list(VIDEOS) if arg == "all" else arg.split(",")
    pv = "auto" if len(sys.argv) > 2 else None
    for k in keys:
        K.run(VIDEOS[k], make_scene(k, VIDEOS[k]), OUT, preview=pv)
