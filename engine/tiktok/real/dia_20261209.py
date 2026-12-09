"""Producción 09/12/2026 — RETO 10.000, día 10 (miércoles). Todo 2D. Voz: core.VOICES (= supertonicR:5, ganadora del A/B del 04/12).
MEJORA DEL DÍA (motor v50): `memory_board()` = reto de MEMORIA reutilizable (estantería con N emoji en rejilla, assert de recuento,
  telón que tapa, círculos de recuento uno a uno) y `chrono()` = CRONÓMETRO EXACTO PARA PAUSAR (marca el tiempo real del vídeo
  en centésimas desde el 'ya', con velocidad configurable para la ronda 2: el espectador mantiene el dedo y hace captura).
  4701 EXPLOTAR · TOP 5 '¿qué animal es MÁS RUIDOSO?' (IFAW 01/03/2024 + Live Science): león 114 dB (se oye a 8 km) · murciélago
       bulldog 140 · ballena azul 188 (canto a 1.600 km) · camarón pistola hasta 200 ('louder than a gunshot') · cachalote 230.
       Matiz IFAW: bajo el agua el sonido no se percibe igual que en tierra.
  4702 EXPLORAR · TEST DE MEMORIA de Navidad (formato nuevo): 5 s para memorizar 16 objetos → ¿cuántos calcetines? (4) → la difícil.
  4703 EXPLOTAR · ¿QUÉ HARÍAS TÚ? 1 polvorón ahora o 2 si esperas 20 minutos (test del malvavisco, Mischel años 60, hasta 20 min;
       Watts, Duncan y Quan, Psychological Science 2018: >900 niños, el vínculo era pequeño y desaparecía al contar familia y entorno; APS 05/06/2018).
  4704 EXPLORAR · PARA EL CRONÓMETRO EN 10,00 (formato nuevo, experimento con el espectador; sin datos que verificar)."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261205 import stick
from dia_20261207 import polvoron, stopwatch
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; TEAL = 0xFF2DD4BF


def ring(c, x, y, r, frac, col):
    c.drawCircle(x, y, r, fill(0xCC0B0D14))
    c.drawArc(skia.Rect.MakeXYWH(x - r + 8, y - r + 8, 2 * r - 16, 2 * r - 16), -90, -360 * clamp(frac), False, stroke(col, 12))


# ============================ 4701 ranking: ¿qué animal es MÁS RUIDOSO?
RANK = [(5, "🦁", "LEÓN", 114, "114 dB"), (4, "🦇", "MURCIÉLAGO BULLDOG", 140, "140 dB"),
        (3, "🐋", "BALLENA AZUL", 188, "188 dB"), (2, "🦐", "CAMARÓN PISTOLA", 200, "200 dB"), (1, "🐳", "CACHALOTE", 230, "230 dB")]
assert [r[3] for r in RANK] == sorted(r[3] for r in RANK)
MAXDB = 230


def waves(c, x, y, t, col, n=4, r0=60, sp=140, a=1.0):
    for i in range(n):
        ph = (t * 1.4 + i / n) % 1
        r = r0 + ph * sp * n / 2
        c.drawArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), -40, 80, False, stroke(with_alpha(col, a * (1 - ph)), 10))


def rank_reveal(sid, lt, d):
    if sid == "h":
        return 0, None
    if sid == "s1":
        return (1, lt - .5) if lt < d * .5 else (2, lt - d * .5)
    return {"s2": (3, lt - .5), "s3": (4, lt - .5), "s4": (5, lt - .5)}.get(sid, (5, 9))


def s_loud(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0B1F33, 0xFF03080F)
    for i in range(30):
        r = random.Random(i)
        x = r.uniform(0, W); y = (r.uniform(0, H) - t * r.uniform(15, 50)) % H
        c.drawCircle(x, y, r.uniform(2, 6), fill(0x334DE3FF))
    if sid == "h":
        # el león ruge... y un sello de 'NI DE CERCA'
        K.glow(c, W / 2, 1120, 380, GOLD, .35)
        K.emoji(c, "🦁", 420, 1120 + 8 * math.sin(t * 6), 330)
        waves(c, 600, 1110, t, GOLD)
        draw_text(c, "¿EL LEÓN?", W / 2, 1490, 96, WHITE, outline=10)
        draw_text(c, "NI ENTRA EN EL PODIO", W / 2, 1610, 66, GOLD, outline=8)
        return
    n, la = rank_reveal(sid, lt, d)
    for i, (pos, em, name, db, lab) in enumerate(RANK):
        y = 860 + (pos - 1) * 150
        shown = i < n
        rect(c, 60, y - 62, W - 120, 124, 0x22FFFFFF if not shown else 0x3DFFFFFF, 24)
        draw_text(c, f"{pos}", 115, y + 22, 64, GOLD if pos == 1 else WHITE)
        if shown:
            k = 1.0 if (i < n - 1 or la is None) else ease_out(clamp(la / .5))
            K.emoji(c, em, 230, y, 96 * (.5 + .5 * k), alpha=k)
            draw_text(c, name, 310, y - 10, 34, WHITE, align="left", shadow=False)
            rect(c, 310, y + 18, W - 580, 20, 0x33FFFFFF, 10)
            rect(c, 310, y + 18, max(8, (W - 580) * db / MAXDB * k), 20, CYAN if pos > 1 else RED, 10)
            draw_text(c, lab, W - 85, y + 30, 40, GOLD if pos == 1 else CYAN, align="right", shadow=False)
        else:
            draw_text(c, "?", 230, y + 22, 72, 0x66FFFFFF, shadow=False)
    draw_text(c, "DECIBELIOS (dB)", W / 2, 1650, 30, 0x99FFFFFF, shadow=False)
    if la is not None and 0 <= la < 1.6 and n > 0:
        pos, em, name, db, lab = RANK[n - 1]
        a = 1 - ease_io((la - 1.0) / .6)
        s = K.ease_back(clamp(la / .35), 2.2)
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .55 * a)))
        K.glow(c, W / 2, 1180, 300, GOLD if pos == 1 else CYAN, .7 * a)
        K.emoji(c, em, W / 2, 1150 + 6 * math.sin(t * 8), 360 * s, alpha=a)
        waves(c, W / 2 + 200, 1150, t, GOLD if pos == 1 else CYAN, a=a)
        draw_text(c, lab, W / 2, 1450, 120 * s, GOLD if pos == 1 else CYAN, alpha=a, outline=12)
    if sid == "s4" and lt > d * .55:
        a = ease_out(clamp((lt - d * .55) / .5))
        rect(c, 110, 1560, W - 220, 120, 0xFF03080F, 26)
        rect(c, 110, 1560, W - 220, 120, with_alpha(0xEE0B2A3A, a), 26)
        draw_text(c, "BAJO EL AGUA NO SUENA IGUAL", W / 2, 1635, 42, with_alpha(CYAN, a), shadow=False)


V4701 = dict(slug="4701_top5_mas_ruidoso", accent=GOLD, drone=0.02, scene=s_loud, mood="epico", music=0.035, voices=K.VOICES,
             send="A QUIEN MÁS RONCA DE TU CASA", dare=("s2", "MÁNDASELO A QUIEN RONCA", 1840),
             rehook=("s3", "EL Nº 2 ES UN CAMARÓN"), reveal=("s4", "EL Nº 1"),
             sfx=[("s1", .5, "click", .2), ("s2", .5, "click", .2), ("s3", .5, "click", .2), ("s4", .5, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Qué animal es el más ruidoso del mundo? Pista: el león ni entra en el podio.",
         cap="¿El animal *MÁS RUIDOSO*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Cinco: el león, ciento catorce decibelios. Cuatro: un murciélago, ciento cuarenta.",
         cap="4. Murciélago: | *140 dB*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Tres: la ballena azul, ciento ochenta y ocho, y su canto llega a mil seiscientos kilómetros.",
         cap="3. Ballena azul: | *188 dB*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="El número dos es un camarón: el camarón pistola chasquea su pinza más fuerte que un disparo.",
         cap="2. *CAMARÓN PISTOLA*: | 200 dB", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Y el uno, el cachalote: doscientos treinta. Eso sí, bajo el agua el sonido no se percibe igual.",
         cap="1. *CACHALOTE*: | 230 dB", hold=0.35),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien ronca más fuerte en tu casa.",
         cap="Mándaselo a quien | *MÁS RONCA*"),
])


def ov_loud(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > 2.2:
        K.tag(c, W / 2, 1840, "IFAW 2024 · LIVE SCIENCE", lt - 2.2, accent=WHITE, size=28)


# ============================ 4702 TEST DE MEMORIA (motor v50: memory_board)
BOARD = ["🎁", "🧦", "⭐", "🍬",
         "🔔", "🎄", "🧦", "🎁",
         "🧦", "⛄", "🍬", "🔔",
         "🎁", "⭐", "🧦", "🍪"]
SOCKS = [i for i, e in enumerate(BOARD) if e == "🧦"]
assert len(BOARD) == 16 and len(SOCKS) == 4 and BOARD[-1] == "🍪" and BOARD.count("🍪") == 1


def cell(i):
    return 205 + (i % 4) * 223, 880 + (i // 4) * 215


def memory_board(c, t, a=1.0, hl=None, hl_k=0.0, cover=0.0):
    """v50: estantería 4×4 con los objetos; `hl` = índices a rodear (recuento uno a uno con hl_k 0–1); `cover` 0–1 = telón que baja."""
    rect(c, 80, 760, W - 160, 880, with_alpha(0xFF3B2414, a), 30)
    for r_ in range(4):
        rect(c, 100, 970 + r_ * 215, W - 200, 18, with_alpha(0xFF7A4B26, a), 6)
    for i, e in enumerate(BOARD):
        x, y = cell(i)
        K.emoji(c, e, x, y + 4 * math.sin(t * 2 + i), 150, alpha=a)
    if hl:
        m = int(clamp(hl_k) * len(hl) + .999) if hl_k > 0 else 0
        for j, i in enumerate(hl[:m]):
            x, y = cell(i)
            c.drawCircle(x, y, 98, stroke(GREEN, 12))
            draw_text(c, str(j + 1), x + 80, y - 60, 60, GREEN, outline=8)
    if cover > 0:
        h = 900 * ease_out(clamp(cover))
        rect(c, 70, 750, W - 140, h, 0xFF8B1E2D, 30)
        for k in range(8):
            x = 110 + k * 120
            c.drawLine(x, 760, x, 750 + h, stroke(0x55000000, 8))


def s_memo(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF1D0F2E, 0xFF07040D)
    snow(c, t, 40, 9, .3)
    if sid == "h":
        memory_board(c, t)
        rect(c, 80, 760, W - 160, 880, 0x99000000, 30)
        ring(c, W / 2, 1200, 150, 1.0, GOLD)
        draw_text(c, "5", W / 2, 1245, 150, WHITE, shadow=False)
        draw_text(c, "SEGUNDOS", W / 2, 1450, 60, GOLD, outline=8)
        draw_text(c, "¿BUENA MEMORIA?", W / 2, 1600, 84, WHITE, outline=10)
        return
    if sid == "s1":
        memory_board(c, t)
        tv = d - 5.2  # 5 s de memoria al final del segmento
        left = clamp(1 - (lt - tv) / 5.0) if lt > tv else 1.0
        ring(c, W / 2, 1760, 80, left, GOLD if left > .2 else RED)
        draw_text(c, str(max(0, math.ceil(left * 5))), W / 2, 1792, 90, WHITE, shadow=False)
        return
    if sid == "s2":
        memory_board(c, t, cover=1.0)
        draw_text(c, "¿CUÁNTOS", W / 2, 1060, 90, WHITE, outline=10)
        K.emoji(c, "🧦", W / 2, 1230 + 8 * math.sin(t * 4), 170)
        draw_text(c, "HABÍA?", W / 2, 1440, 90, WHITE, outline=10)
        for i, o in enumerate(("3", "4", "5")):
            x = W / 2 + (i - 1) * 250
            rect(c, x - 95, 1520, 190, 130, 0xFF1B2030, 28)
            draw_text(c, o, x, 1615, 96, GOLD, shadow=False)
        return
    if sid == "s3":
        up = 1 - ease_out(clamp(lt / .6))
        memory_board(c, t, hl=SOCKS, hl_k=clamp((lt - .6) / max(.5, d - 1.6)), cover=up)
        return
    if sid == "s4":
        memory_board(c, t, cover=1.0)
        draw_text(c, "LA DIFÍCIL:", W / 2, 1010, 80, GOLD, outline=8)
        draw_text(c, "¿QUÉ HABÍA AQUÍ?", W / 2, 1120, 76, WHITE, outline=8)
        x, y = cell(15)
        p = .5 + .5 * math.sin(t * 6)
        rect(c, x - 100, y - 100, 200, 200, with_alpha(GOLD, .25 + .25 * p), 26)
        draw_text(c, "?", x, y + 45, 150, WHITE, outline=10)
        return
    memory_board(c, t, cover=1.0)
    draw_text(c, "¿CUÁNTAS", W / 2, 1000, 90, WHITE, outline=10)
    draw_text(c, "ACERTASTE?", W / 2, 1110, 90, GOLD, outline=10)


V4702 = dict(slug="4702_test_memoria_navidad", accent=GOLD, drone=0.02, scene=s_memo, mood="misterio", music=0.03, voices=K.VOICES,
             send="A QUIEN PRESUME DE MEMORIA", dare=("s2", "RETA A QUIEN PRESUME DE MEMORIA", 1840),
             rehook=("s4", "AHORA LA DIFÍCIL"), reveal=("s3", "LA RESPUESTA"),
             sfx=[("s1", "e0.2", "tick", .2), ("s1", "e1.2", "tick", .2), ("s1", "e2.2", "tick", .2), ("s1", "e3.2", "tick", .2),
                  ("s1", "e4.2", "tick", .2), ("s1", "e5.1", "bell", .18), ("s3", .7, "click", .2)], segs=[
    dict(id="h", who="nar", say="Tienes cinco segundos para memorizar esta estantería. Luego te hago una pregunta.",
         cap="Memoriza en *5 SEGUNDOS*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Mira bien todos los objetos. ¡Ya!",
         cap="*¡YA!*", hold=5.2),
    dict(id="s2", who="nar", cut=True, say="Se acabó. Sin hacer trampa: ¿cuántos calcetines había?",
         cap="¿Cuántos *CALCETINES*?", hold=1.2),
    dict(id="s3", who="nar", cut=True, say="Había cuatro calcetines. Si has acertado, vas muy bien.",
         cap="Había *4*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="Ahora la difícil: ¿qué había en la esquina de abajo, a la derecha?",
         cap="¿Qué había *AQUÍ*?", hold=1.0),
    dict(id="cta", who="nar", cut=True, say="Comenta tu respuesta sin volver a mirar, y mándaselo a quien presume de memoria.",
         cap="Comenta *SIN MIRAR*"),
])


def ov_memo(c, t, P):
    pass


# ============================ 4703 ¿qué harías tú? 1 polvorón ahora o 2 si esperas
def s_espera(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF2A1708, 0xFF0B0603)
    snow(c, t, 35, 4, .25)
    c.drawRect(skia.Rect.MakeXYWH(0, 1450, W, H - 1450), fill(0xFF3A2414))
    if sid in ("h", "cta"):
        y0 = 1080 if sid == "h" else 880
        c.drawOval(skia.Rect.MakeXYWH(120, y0 + 40, 340, 90), fill(0xFFEDE7DD))
        polvoron(c, 290, y0 + 10 + 6 * math.sin(t * 3), 1.05)
        c.drawOval(skia.Rect.MakeXYWH(620, y0 + 40, 340, 90), fill(0xFFEDE7DD))
        polvoron(c, 730, y0 + 5, .95, rot=-.1); polvoron(c, 850, y0 + 15, .95, rot=.1)
        draw_text(c, "AHORA", 290, y0 - 170, 66, GREEN, outline=8)
        draw_text(c, "EN 20 MIN", 790, y0 - 170, 62, GOLD, outline=8)
        draw_text(c, "VS", W / 2, y0 + 20, 80, WHITE, outline=8)
        if sid == "h":
            draw_text(c, "¿QUÉ HARÍAS TÚ?", W / 2, 1600, 80, WHITE, outline=10)
        return
    if sid == "s1":
        # niño frente al polvorón con el reloj de 20 minutos
        frac = (lt / max(1, d)) * .35
        stopwatch(c, 800, 980, 150, frac, GOLD, t)
        draw_text(c, "20:00", 800, 1220, 60, GOLD)
        stick(c, 330, 1420, .9, t, mic=False)
        polvoron(c, 560, 1380, .8)
        draw_text(c, "AÑOS 60", W / 2, 800, 70, WHITE, outline=8)
        return
    if sid == "s2":
        k = ease_out(clamp((lt - .3) / .8))
        for i, (lab, h_, col) in enumerate((("COMIERON YA", 200, RED), ("ESPERARON", 420, GREEN))):
            x = 330 + i * 420
            rect(c, x - 110, 1450 - h_ * k, 220, h_ * k, col, 16)
            draw_text(c, lab, x, 1520, 42, WHITE, shadow=False)
        draw_text(c, "¿MÁS ÉXITO DE MAYORES?", W / 2, 850, 58, WHITE, outline=8)
        return
    if sid == "s3":
        n = int(clamp((lt - .2) / max(.5, d - 1.0)) * 900)
        for i in range(n):
            x = 90 + (i % 30) * 31; y = 860 + (i // 30) * 20
            c.drawCircle(x, y, 8, fill(CYAN))
        draw_text(c, f"{n}", W / 2, 1560, 120, WHITE, outline=10)
        draw_text(c, "NIÑOS · 2018", W / 2, 1660, 52, CYAN, shadow=False)
        return
    # s4: las barras se igualan
    k = ease_out(clamp((lt - .2) / 1.0))
    for i, (lab, h0, col) in enumerate((("COMIERON YA", 200, RED), ("ESPERARON", 420, GREEN))):
        x = 330 + i * 420; h_ = lerp(h0, 300, k)
        rect(c, x - 110, 1450 - h_, 220, h_, col, 16)
        draw_text(c, lab, x, 1520, 42, WHITE, shadow=False)
    draw_text(c, "CONTANDO LA FAMILIA…", W / 2, 850, 58, GOLD, outline=8)


V4703 = dict(slug="4703_que_harias_polvoron_espera", accent=GOLD, drone=0.02, scene=s_espera, mood="luz", music=0.035, voices=K.VOICES,
             send="A QUIEN SE COME EL TURRÓN ANTES", dare=("s1", "MÁNDASELO A QUIEN NO AGUANTA", 1840),
             rehook=("s3", "PERO EN 2018 LO REPITIERON"),
             sfx=[("s1", .4, "tick", .2), ("s3", .3, "bubble", .18)], segs=[
    dict(id="h", who="nar", say="¿Qué harías tú? Un polvorón ahora, o dos si aguantas veinte minutos sin tocarlo.",
         cap="¿*1 AHORA* o *2* después?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Es el famoso test del malvavisco: en los años sesenta, Walter Mischel se lo hizo a niños pequeños.",
         cap="El test del *MALVAVISCO*", hold=0.3),
    dict(id="s2", who="nar", cut=True, say="Durante décadas se dijo que los que aguantaban tenían más éxito de mayores.",
         cap="¿Más *ÉXITO*?", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Pero en dos mil dieciocho lo repitieron con más de novecientos niños.",
         cap="*900 NIÑOS*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y la ventaja era pequeña, y casi desaparecía al tener en cuenta su familia y su entorno.",
         cap="La ventaja *DESAPARECÍA*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Comenta uno o dos, y mándaselo a quien se come el turrón antes de Nochebuena.",
         cap="Comenta *UNO* o *DOS*"),
])


def ov_espera(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s3" and lt > 1.8:
        K.tag(c, W / 2, 1840, "WATTS, DUNCAN Y QUAN · PSYCHOLOGICAL SCIENCE 2018", lt - 1.8, accent=WHITE, size=24)
    if sid == "s1" and lt > 2.4:
        K.tag(c, W / 2, 1840, "WALTER MISCHEL · AÑOS 60 · HASTA 20 MIN", lt - 2.4, accent=WHITE, size=26)


# ============================ 4704 PARA EL CRONÓMETRO EN 10,00 (motor v50: chrono)
R1_HOLD, R2_HOLD, R2_SPEED = 11.4, 6.2, 2.0


def chrono(c, x, y, secs, col, big=170, stopped=False):
    """v50: cronómetro digital con centésimas que marca el tiempo REAL (secs) desde el 'ya': pausable al frame."""
    rect(c, x - 420, y - 170, 840, 300, 0xFF0B0D14, 40)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 420, y - 170, 840, 300), 40, 40), stroke(with_alpha(col, .9), 8))
    s = max(0.0, secs)
    txt = f"{int(s):02d},{int((s % 1) * 100):02d}"
    draw_text(c, txt, x, y + 60, big, col if not stopped else GOLD, shadow=False)


def s_chrono(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0E1B2B, 0xFF04080E)
    stars(c, t, 50, 3, 900, .4)
    if sid != "cta":
        draw_text(c, "OBJETIVO: 10,00", W / 2, 840, 64, GOLD, outline=8)
    if sid == "h":
        chrono(c, W / 2, 1150, 10.0, WHITE)
        K.emoji(c, "👆", W / 2 + 330, 1400 + 20 * math.sin(t * 6), 170)
        draw_text(c, "MANTÉN EL DEDO", W / 2, 1560, 66, WHITE, outline=8)
        draw_text(c, "JUSTO EN 10,00", W / 2, 1650, 66, GOLD, outline=8)
        return
    if sid == "s1":
        start = d - R1_HOLD
        chrono(c, W / 2, 1150, lt - start if lt > start else 0.0, WHITE)
        draw_text(c, "RONDA 1", W / 2, 1450, 70, CYAN, outline=8)
        return
    if sid == "s2":
        start = d - R2_HOLD
        chrono(c, W / 2, 1150, (lt - start) * R2_SPEED if lt > start else 0.0, RED)
        draw_text(c, "RONDA 2 · x2", W / 2, 1450, 70, RED, outline=8)
        return
    chrono(c, W / 2, 960, 10.0, GOLD, stopped=True)


V4704 = dict(slug="4704_para_el_cronometro_10", accent=GOLD, drone=0.015, scene=s_chrono, mood="epico", music=0.03, voices=K.VOICES,
             send="A QUIEN PRESUME DE REFLEJOS", rehook=("s2", "RONDA 2: EL DOBLE DE RÁPIDO"),
             sfx=[("s1", f"e{k}", "tick", .16) for k in range(1, 11)] + [("s2", f"e{k}", "tick", .16) for k in (.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5)],
             segs=[
    dict(id="h", who="nar", say="Para el cronómetro justo en diez segundos: mantén el dedo en la pantalla y haz captura.",
         cap="Páralo en *10,00*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Ronda uno. Tres, dos, uno, ¡ya!",
         cap="*¡YA!*", hold=R1_HOLD),
    dict(id="s2", who="nar", cut=True, say="Ronda dos, el doble de rápido. ¡Ya!",
         cap="*x2*", hold=R2_HOLD),
    dict(id="cta", who="nar", cut=True, say="Comenta tu tiempo, y mándaselo a quien dice que tiene buenos reflejos.",
         cap="Comenta tu *TIEMPO*"),
])


def ov_chrono(c, t, P):
    pass


VIDEOS = {"4701": V4701, "4702": V4702, "4703": V4703, "4704": V4704}
OVS = {"4701": ov_loud, "4702": ov_memo, "4703": ov_espera, "4704": ov_chrono}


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
            print(k, round(tot, 1), "AVISO: >35 s" if tot > 35 else "ok", {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    keys = list(VIDEOS) if arg == "all" else arg.split(",")
    pv = "auto" if len(sys.argv) > 2 else None
    for k in keys:
        K.run(VIDEOS[k], make_scene(k, VIDEOS[k]), OUT, preview=pv)
