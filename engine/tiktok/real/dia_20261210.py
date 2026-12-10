"""Producción 10/12/2026 — RETO 10.000, día 11 (jueves). Todo 2D. Voz: core.VOICES (= supertonicR:5, ganadora del A/B del 04/12).
MEJORA DEL DÍA (motor v51): `spiral_field()` = espiral logarítmica rotatoria generada por numpy (malla polar precalculada, ~1 ms/frame)
  para ILUSIONES DE POSTEFECTO DE MOVIMIENTO en directo (con steady=True), y `memory_board2()` = reto de memoria GENÉRICO
  (cualquier tablero/rejilla, tiempo configurable, assert de recuento) para poder sacar un nivel nuevo cada día como serie.
  4801 EXPLOTAR · TOP 5 '¿quién MUERDE más fuerte?' (BBC Science Focus 29/04/2023: gorila 1.300 psi · jaguar 1.500 · hipopótamo 1.800 ·
       caimán americano 2.125 · cocodrilo marino 3.700; humano 162; National Geographic 16/03/2012: Erickson, PLoS ONE, 23 especies,
       el marino 3.700 psi = 16.460 N, la mayor medida). Se deja fuera el '5.000 psi del cocodrilo del Nilo' (no es medida del estudio).
       Veces tu mordida: 8, 9, 11, 13, 23 (cálculo propio).
  4802 EXPLOTAR · TEST DE MEMORIA NIVEL 2 (el nivel 1 del 09/12: 1.396 de alcance, 6 comentarios, 16,1 s): 4 s, ¿cuántas estrellas? (5) y la difícil.
  4803 EXPLORAR · COMPARACIÓN DE ESCALA: el Gordo en monedas de 1 céntimo (400.000 €/décimo, ARA 04/12/2026; BCE: 2,30 g, 1,67 mm, 16,25 mm):
       40 millones de monedas = 92 t; torre de 66,8 km (7,5 Everest de 8.849 m); en fila 650 km (> Madrid–Barcelona). Cálculo propio con assert.
  4804 EXPLORAR · ILUSIÓN EN DIRECTO: postefecto de movimiento (ilusión de la cascada). Robert Addams, cataratas de Foyers (Escocia),
       publicado en 1834: tras mirar el agua caer, las rocas parecían subir (The Scientist, 'Falling Water, Rising Rocks, 1834')."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; COPPER = 0xFFC8743A


def ring(c, x, y, r, frac, col):
    c.drawCircle(x, y, r, fill(0xCC0B0D14))
    c.drawArc(skia.Rect.MakeXYWH(x - r + 8, y - r + 8, 2 * r - 16, 2 * r - 16), -90, -360 * clamp(frac), False, stroke(col, 12))


# ============================ 4801 ranking: ¿quién MUERDE más fuerte?
HUMAN = 162
RANK = [(5, "🦍", "GORILA", 1300), (4, "🐆", "JAGUAR", 1500), (3, "🦛", "HIPOPÓTAMO", 1800),
        (2, "🐊", "CAIMÁN AMERICANO", 2125), (1, "🐊", "COCODRILO MARINO", 3700)]
assert [r[3] for r in RANK] == sorted(r[3] for r in RANK)
TIMES = [round(r[3] / HUMAN) for r in RANK]
assert TIMES == [8, 9, 11, 13, 23], TIMES
MAXP = 3700


def jaws(c, x, y, s, t, col=WHITE):
    """mandíbula que se cierra de golpe (2 filas de dientes)."""
    k = abs(math.sin(t * 3.2)) ** 3
    gap = 70 * s * (1 - k)
    for side in (-1, 1):
        yy = y + side * (gap + 10 * s)
        rect(c, x - 220 * s, yy - 18 * s if side < 0 else yy, 440 * s, 18 * s, 0xFFE05A6A, 9 * s)
        for i in range(9):
            tx = x - 200 * s + i * 50 * s
            p = skia.Path()
            p.moveTo(tx, yy + (0 if side > 0 else 0)); p.lineTo(tx + 44 * s, yy); p.lineTo(tx + 22 * s, yy - side * 46 * s); p.close()
            c.drawPath(p, fill(col))


def rank_reveal(sid, lt, d):
    if sid == "h":
        return 0, None
    if sid == "s1":
        return (1, lt - .5) if lt < d * .5 else (2, lt - d * .5)
    return {"s2": (3, lt - .5), "s3": (4, lt - .5), "s4": (5, lt - .5)}.get(sid, (5, 9))


def s_bite(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF14261A, 0xFF050B07)
    for i in range(24):
        r = random.Random(i)
        x = r.uniform(0, W); y = (r.uniform(0, H) + t * r.uniform(10, 40)) % H
        c.drawCircle(x, y, r.uniform(2, 5), fill(0x334ADE80))
    if sid == "h":
        K.glow(c, W / 2, 1130, 380, RED, .3)
        K.emoji(c, "🐊", W / 2, 1000 + 6 * math.sin(t * 5), 300)
        jaws(c, W / 2, 1290, .9, t)
        draw_text(c, "TU MORDIDA: x1", W / 2, 1520, 76, WHITE, outline=10)
        draw_text(c, "¿Y LA SUYA?", W / 2, 1630, 96, GOLD, outline=10)
        return
    n, la = rank_reveal(sid, lt, d)
    # barra de referencia: TU mordida
    y0 = 800
    rect(c, 60, y0 - 50, W - 120, 100, 0x2AFFFFFF, 22)
    K.emoji(c, "😬", 140, y0, 70)
    draw_text(c, "TÚ", 220, y0 + 14, 36, WHITE, align="left", shadow=False)
    rect(c, 300, y0 - 8, max(8, (W - 560) * HUMAN / MAXP), 20, 0xFFAAB4C0, 10)
    draw_text(c, "x1", W - 85, y0 + 14, 40, 0xFFAAB4C0, align="right", shadow=False)
    for i, (pos, em, name, ps) in enumerate(RANK):
        y = 940 + (pos - 1) * 150
        shown = i < n
        rect(c, 60, y - 62, W - 120, 124, 0x22FFFFFF if not shown else 0x3DFFFFFF, 24)
        draw_text(c, f"{pos}", 115, y + 22, 64, GOLD if pos == 1 else WHITE)
        if shown:
            k = 1.0 if (i < n - 1 or la is None) else ease_out(clamp(la / .5))
            K.emoji(c, em, 230, y, 96 * (.5 + .5 * k), alpha=k)
            draw_text(c, name, 300, y - 10, 34, WHITE, align="left", shadow=False)
            rect(c, 300, y + 18, W - 560, 20, 0x33FFFFFF, 10)
            rect(c, 300, y + 18, max(8, (W - 560) * ps / MAXP * k), 20, GREEN if pos > 1 else RED, 10)
            draw_text(c, f"x{TIMES[i]}", W - 85, y + 30, 46, GOLD if pos == 1 else GREEN, align="right", shadow=False)
        else:
            draw_text(c, "?", 230, y + 22, 72, 0x66FFFFFF, shadow=False)
    draw_text(c, "VECES TU MORDIDA", W / 2, 1720, 30, 0x99FFFFFF, shadow=False)
    if la is not None and 0 <= la < 1.6 and n > 0:
        pos, em, name, ps = RANK[n - 1]
        a = 1 - ease_io((la - 1.0) / .6)
        s = K.ease_back(clamp(la / .35), 2.2)
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .55 * a)))
        K.glow(c, W / 2, 1180, 300, GOLD if pos == 1 else GREEN, .7 * a)
        K.emoji(c, em, W / 2, 1120 + 6 * math.sin(t * 8), 340 * s, alpha=a)
        draw_text(c, f"x{TIMES[n - 1]}", W / 2, 1450, 140 * s, GOLD if pos == 1 else GREEN, alpha=a, outline=12)


V4801 = dict(slug="4801_top5_mordida_fuerte", accent=GOLD, drone=0.02, scene=s_bite, mood="epico", music=0.035, voices=K.VOICES,
             send="A QUIEN MUERDE EL BOLI", dare=("s2", "MÁNDASELO A QUIEN MUERDE", 1840),
             rehook=("s3", "EL Nº 2 NO ES EL TIBURÓN"), reveal=("s4", "EL Nº 1"),
             sfx=[("s1", .5, "click", .2), ("s2", .5, "click", .2), ("s3", .5, "click", .2), ("s4", .5, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Qué animal muerde más fuerte? Te lo digo en veces tu mordida.",
         cap="¿Quién *MUERDE* más fuerte?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Cinco: el gorila, ocho veces tu mordida. Cuatro: el jaguar, nueve veces.",
         cap="Gorila *x8* | Jaguar *x9*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Tres: el hipopótamo, once veces más fuerte que tú.",
         cap="3. Hipopótamo: *x11*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="El número dos es el caimán americano: trece veces tu mordida.",
         cap="2. *CAIMÁN*: x13", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Y el uno, el cocodrilo marino: veintitrés veces. Es la mordida más fuerte jamás medida.",
         cap="1. *COCODRILO MARINO*: | x23", hold=0.35),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien se pasa el día mordiendo el boli.",
         cap="Mándaselo a quien | *MUERDE EL BOLI*"),
])


def ov_bite(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > 1.8:
        K.tag(c, W / 2, 1840, "BBC SCIENCE FOCUS 2023", lt - 1.8, accent=WHITE, size=28)
    if sid == "s4" and lt > 2.6:
        K.tag(c, W / 2, 1840, "ERICKSON · PLOS ONE 2012", lt - 2.6, accent=WHITE, size=28)


# ============================ 4802 TEST DE MEMORIA NIVEL 2 (motor v51: memory_board2)
BOARD2 = ["⭐", "🎁", "🔔", "🍬",
          "🎄", "⭐", "🧦", "⛄",
          "🍪", "🔔", "⭐", "🎁",
          "⭐", "🦌", "🍬", "⭐"]
STARS = [i for i, e in enumerate(BOARD2) if e == "⭐"]
assert len(BOARD2) == 16 and len(STARS) == 5 and BOARD2[0] == "⭐" and BOARD2.count("🦌") == 1 and BOARD2[13] == "🦌"
MEM_SECS = 4.0


def memory_board2(c, t, board, cols=4, a=1.0, hl=None, hl_k=0.0, cover=0.0, x0=80, y0=760, w=W - 160, h=880, col=0xFF3B2414):
    """v51: tablero de memoria GENÉRICO (cualquier lista y nº de columnas). `hl` = índices que se rodean uno a uno con
    `hl_k` 0–1; `cover` 0–1 = telón que baja. Devuelve la función cell(i) -> (x, y) para poder señalar casillas."""
    rows = math.ceil(len(board) / cols)
    cw, ch = w / cols, h / rows
    cell = lambda i: (x0 + cw * (i % cols + .5), y0 + ch * (i // cols + .5) - 10)
    rect(c, x0, y0, w, h, with_alpha(col, a), 30)
    for r_ in range(rows):
        rect(c, x0 + 20, y0 + ch * (r_ + 1) - 26, w - 40, 18, with_alpha(0xFF7A4B26, a), 6)
    sz = min(cw, ch) * .68
    for i, e in enumerate(board):
        x, y = cell(i)
        K.emoji(c, e, x, y + 4 * math.sin(t * 2 + i), sz, alpha=a)
    if hl:
        m = int(clamp(hl_k) * len(hl) + .999) if hl_k > 0 else 0
        for j, i in enumerate(hl[:m]):
            x, y = cell(i)
            c.drawCircle(x, y, sz * .65, stroke(GREEN, 12))
            draw_text(c, str(j + 1), x + sz * .55, y - sz * .4, 60, GREEN, outline=8)
    if cover > 0:
        hh = (h + 20) * ease_out(clamp(cover))
        rect(c, x0 - 10, y0 - 10, w + 20, hh, 0xFF1E3A8B, 30)
        for k in range(8):
            x = x0 + 30 + k * (w - 60) / 7
            c.drawLine(x, y0, x, y0 - 10 + hh, stroke(0x55000000, 8))
    return cell


def s_memo2(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0F1D2E, 0xFF04070D)
    snow(c, t, 40, 9, .3)
    if sid == "h":
        memory_board2(c, t, BOARD2)
        rect(c, 80, 760, W - 160, 880, 0x99000000, 30)
        draw_text(c, "NIVEL 2", W / 2, 960, 110, GOLD, outline=12)
        ring(c, W / 2, 1230, 150, 1.0, RED)
        draw_text(c, "4", W / 2, 1275, 150, WHITE, shadow=False)
        draw_text(c, "SEGUNDOS", W / 2, 1480, 60, RED, outline=8)
        draw_text(c, "¿LO SUPERAS?", W / 2, 1610, 84, WHITE, outline=10)
        return
    if sid == "s1":
        memory_board2(c, t, BOARD2)
        tv = d - (MEM_SECS + .2)
        left = clamp(1 - (lt - tv) / MEM_SECS) if lt > tv else 1.0
        ring(c, W / 2, 1760, 80, left, GOLD if left > .25 else RED)
        draw_text(c, str(max(0, math.ceil(left * MEM_SECS))), W / 2, 1792, 90, WHITE, shadow=False)
        return
    if sid == "s2":
        memory_board2(c, t, BOARD2, cover=1.0)
        draw_text(c, "¿CUÁNTAS", W / 2, 1000, 90, WHITE, outline=10)
        K.emoji(c, "⭐", W / 2, 1190 + 8 * math.sin(t * 4), 170)
        draw_text(c, "HABÍA?", W / 2, 1400, 90, WHITE, outline=10)
        for i, o in enumerate(("4", "5", "6")):
            x = W / 2 + (i - 1) * 250
            rect(c, x - 95, 1480, 190, 130, 0xFF1B2030, 28)
            draw_text(c, o, x, 1575, 96, GOLD, shadow=False)
        return
    if sid == "s3":
        up = 1 - ease_out(clamp(lt / .6))
        memory_board2(c, t, BOARD2, hl=STARS, hl_k=clamp((lt - .6) / max(.5, d - 1.6)), cover=up)
        return
    if sid == "s4":
        cell = memory_board2(c, t, BOARD2, cover=1.0)
        draw_text(c, "LA DIFÍCIL:", W / 2, 1060, 80, GOLD, outline=8)
        draw_text(c, "¿QUÉ HABÍA AQUÍ?", W / 2, 1170, 76, WHITE, outline=8)
        x, y = cell(13)
        p = .5 + .5 * math.sin(t * 6)
        rect(c, x - 100, y - 100, 200, 200, with_alpha(GOLD, .25 + .25 * p), 26)
        draw_text(c, "?", x, y + 45, 150, WHITE, outline=10)
        return
    memory_board2(c, t, BOARD2, cover=1.0)
    draw_text(c, "MAÑANA", W / 2, 880, 80, WHITE, outline=10)
    draw_text(c, "NIVEL 3", W / 2, 985, 96, GOLD, outline=10)


V4802 = dict(slug="4802_test_memoria_nivel2", accent=GOLD, drone=0.02, scene=s_memo2, mood="misterio", music=0.03, voices=K.VOICES,
             send="A QUIEN PRESUME DE MEMORIA", dare=("s2", "RETA A QUIEN PRESUME DE MEMORIA", 1840),
             rehook=("s4", "AHORA LA DIFÍCIL"), reveal=("s3", "LA RESPUESTA"),
             sfx=[("s1", f"e{0.2 + k}", "tick", .2) for k in range(4)] + [("s1", "e4.1", "bell", .18), ("s3", .7, "click", .2)], segs=[
    dict(id="h", who="nar", say="Nivel dos: ayer tenías cinco segundos, hoy solo tienes cuatro para memorizarlo todo.",
         cap="*NIVEL 2*: solo *4 SEGUNDOS*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Mira bien todos los objetos. ¡Ya!",
         cap="*¡YA!*", hold=MEM_SECS + .2),
    dict(id="s2", who="nar", cut=True, say="Se acabó, y sin hacer trampa: ¿cuántas estrellas había?",
         cap="¿Cuántas *ESTRELLAS*?", hold=1.2),
    dict(id="s3", who="nar", cut=True, say="Había cinco estrellas. Si has acertado, tienes muy buena memoria.",
         cap="Había *5*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="Ahora la difícil: ¿qué había abajo, en la segunda casilla?",
         cap="¿Qué había *AQUÍ*?", hold=1.0),
    dict(id="cta", who="nar", cut=True, say="Comenta tu respuesta sin volver a mirar, y sígueme: mañana sale el nivel tres.",
         cap="Comenta *SIN MIRAR* | mañana *NIVEL 3*"),
])


def ov_memo2(c, t, P):
    pass


# ============================ 4803 COMPARACIÓN DE ESCALA: el Gordo en céntimos
PRIZE_EUR = 400_000
COINS = PRIZE_EUR * 100
G, MM_T, MM_D = 2.30, 1.67, 16.25      # BCE: peso (g), grosor y diámetro (mm) del céntimo
TON = COINS * G / 1e6
TOWER_KM = COINS * MM_T / 1e6
LINE_KM = COINS * MM_D / 1e6
EVEREST = 8849
assert COINS == 40_000_000 and abs(TON - 92) < 1e-9 and abs(TOWER_KM - 66.8) < 1e-9 and abs(LINE_KM - 650) < 1e-9
assert round(TOWER_KM * 1000 / EVEREST, 1) == 7.5
CARS = round(TON / 1.5)   # coche medio ~1,5 t (aprox., se dice 'unos')
assert CARS == 61


def coin(c, x, y, r, a=1.0, tilt=1.0):
    c.drawOval(skia.Rect.MakeXYWH(x - r, y - r * tilt, 2 * r, 2 * r * tilt), fill(with_alpha(0xFF8A4A20, a)))
    c.drawOval(skia.Rect.MakeXYWH(x - r * .86, y - r * .86 * tilt - 2, 1.72 * r, 1.72 * r * tilt), fill(with_alpha(COPPER, a)))
    if r > 30:
        draw_text(c, "1", x, y + r * .32 * tilt, r * .9 * tilt, with_alpha(0xFF8A4A20, a), shadow=False)


def coin_pile(c, t, x, y, n, seed=3):
    r_ = random.Random(seed)
    pts = []
    for i in range(n):
        row = int(math.sqrt(i))
        px = x + r_.uniform(-1, 1) * (260 - row * 12)
        py = y - row * 20 + r_.uniform(-12, 12)
        pts.append((py, px))
    for py, px in sorted(pts):
        coin(c, px, py, 34, tilt=.45)


def s_gordo(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF2B1608, 0xFF0A0503)
    snow(c, t, 30, 5, .2)
    if sid == "h":
        coin_pile(c, t, W / 2, 1300, 140)
        coin(c, W / 2, 930 + 18 * math.sin(t * 4), 130, tilt=abs(math.cos(t * 2.5)) * .65 + .35)
        draw_text(c, "¿TE LO LLEVAS", W / 2, 1470, 84, WHITE, outline=10)
        draw_text(c, "A CASA?", W / 2, 1570, 84, GOLD, outline=10)
        return
    if sid == "s1":
        k = ease_out(clamp(lt / max(1, d - .4)))
        coin_pile(c, t, W / 2, 1450, int(20 + 180 * k))
        draw_text(c, f"{int(COINS * k):,}".replace(",", "."), W / 2, 960, 110, GOLD, outline=10)
        draw_text(c, "MONEDAS", W / 2, 1070, 60, WHITE, outline=8)
        return
    if sid == "s2":
        k = clamp((lt - .3) / max(1, d - 1))
        n = int(CARS * k)
        for i in range(n):
            x = 140 + (i % 8) * 114; y = 1000 + (i // 8) * 82
            K.emoji(c, "🚗", x, y, 78)
        draw_text(c, "92 TONELADAS", W / 2, 860, 96, GOLD, outline=10)
        if k >= 1:
            draw_text(c, f"= {CARS} COCHES", W / 2, 1690, 70, WHITE, outline=8)
        return
    if sid == "s3":
        k = ease_io(clamp((lt - .2) / max(1, d - .8)))
        base, top = 1720, 760
        ev_h = (base - top) / 7.5
        for j in range(8):  # 7,5 Everest apilados a escala (referencia fija)
            yb = base - j * ev_h; fr = .5 if j == 7 else 1.0
            p = skia.Path(); p.moveTo(150, yb); p.lineTo(390, yb); p.lineTo(270, yb - ev_h * fr); p.close()
            c.drawPath(p, fill(0xFF8EA3B8 if j % 2 == 0 else 0xFFC9D6E3))
            if j < 7:
                draw_text(c, str(j + 1), 270, yb - 14, 34, 0xFF1B2030, shadow=False)
        draw_text(c, "EVEREST", 270, base + 50, 36, WHITE, shadow=False)
        hh = (base - top) * k
        rect(c, 620, base - hh, 110, hh, COPPER, 10)
        for yy in range(int(base - hh), base, 12):
            c.drawLine(620, yy, 730, yy, stroke(0x668A4A20, 3))
        coin(c, 675, base - hh, 55, tilt=.35)
        draw_text(c, f"{TOWER_KM * k:.1f} KM".replace(".", ","), 900, max(800, base - hh + 20), 58, GOLD, outline=8)
        draw_text(c, "TORRE", 675, base + 50, 36, WHITE, shadow=False)
        return
    if sid == "s4":
        k = ease_io(clamp(lt / max(1, d - .5)))
        x1, y1, x2, y2 = 220, 1300, 880, 1060
        c.drawLine(x1, y1, lerp(x1, x2 + 80, k), lerp(y1, y2 - 30, k), stroke(COPPER, 14))
        for (x, y, lab) in ((x1, y1, "MADRID"), (x2, y2, "BARCELONA")):
            c.drawCircle(x, y, 18, fill(WHITE))
            draw_text(c, lab, x, y + 80, 46, WHITE, outline=6)
        draw_text(c, f"{int(LINE_KM * k)} KM", W / 2, 900, 110, GOLD, outline=10)
        draw_text(c, "EN FILA", W / 2, 1520, 64, WHITE, outline=8)
        return
    coin_pile(c, t, W / 2, 1300, 140)


V4803 = dict(slug="4803_gordo_en_centimos", accent=GOLD, drone=0.02, scene=s_gordo, mood="epico", music=0.035, voices=K.VOICES,
             send="A QUIEN YA TIENE EL DÉCIMO", dare=("s4", "MÁNDASELO A QUIEN JUEGA", 1840),
             rehook=("s3", "Y SI LAS APILAS…"), vote=("s2", ("SÍ", "NO"), 1, 1770),
             sfx=[("s1", .3, "bubble", .18), ("s2", .4, "click", .2), ("s3", .3, "tick", .18), ("s4", .4, "bell", .18)], segs=[
    dict(id="h", who="nar", say="Si te tocara el Gordo en monedas de un céntimo, ¿podrías llevártelo a casa?",
         cap="El *GORDO* en *CÉNTIMOS*", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Un décimo premiado son cuatrocientos mil euros: cuarenta millones de monedas.",
         cap="*40 MILLONES* de monedas", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Pesan noventa y dos toneladas, lo mismo que unos sesenta coches. Imposible.",
         cap="*92 TONELADAS*", hold=0.4),
    dict(id="s3", who="nar", cut=True, say="Y si las apilas, la torre mide casi sesenta y siete kilómetros: siete Everest y medio.",
         cap="*66,8 KM* de torre", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="Puestas en fila, llegarían de Madrid a Barcelona y sobraría camino.",
         cap="*650 KM* en fila", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien ya tiene su décimo, y comenta qué harías tú con el premio.",
         cap="Mándaselo a quien | tiene *SU DÉCIMO*"),
])


def ov_gordo(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > 2.0:
        K.tag(c, W / 2, 1840, "SORTEO 22/12 · 400.000 € AL DÉCIMO", lt - 2.0, accent=WHITE, size=28)
    if sid == "s3" and lt > 1.5:
        K.tag(c, W / 2, 1840, "BCE: 2,30 g · 1,67 mm · CÁLCULO PROPIO", lt - 1.5, accent=WHITE, size=26)


# ============================ 4804 ILUSIÓN EN DIRECTO: postefecto de movimiento (motor v51: spiral_field)
SPI_R = 470
_yy, _xx = np.mgrid[-SPI_R:SPI_R, -SPI_R:SPI_R].astype(np.float32)
_rr = np.sqrt(_xx ** 2 + _yy ** 2) + 1e-3
_th = np.arctan2(_yy, _xx)
_mask = (_rr < SPI_R - 2)
_lr = np.log(_rr)


def spiral_field(c, t, x, y, speed=1.6, arms=6, twist=3.2, a=1.0):
    """v51: espiral logarítmica que gira (la fase avanza con t). Gira 'hacia dentro' = el ojo ve que todo se encoge;
    tras 15–20 s, lo quieto parece EXPANDIRSE (postefecto de movimiento). Se genera por numpy en cada frame."""
    v = np.sin(arms * _th + twist * arms * _lr * .5 + speed * 2 * math.pi * t)
    img = np.where(v > 0, 245, 18).astype(np.uint8)
    img[~_mask] = 0
    alpha = (_mask * 255 * a).astype(np.uint8)
    rgba = np.dstack([img, img, img, alpha]).copy()
    im = skia.Image.fromarray(rgba, colorType=skia.ColorType.kRGBA_8888_ColorType)
    c.drawImage(im, x - SPI_R, y - SPI_R)
    c.drawCircle(x, y, 16, fill(RED))


STARE = 15.0


def s_cascada(c, t, P, V):
    sid, lt, d = seg(P, t)
    c.drawPaint(skia.Paint(Color=0xFF101216))
    if sid == "h":
        spiral_field(c, t, W / 2, 1160)
        draw_text(c, "MIRA EL PUNTO ROJO", W / 2, 1720, 64, WHITE, outline=8)
        return
    if sid == "s1":
        spiral_field(c, t, W / 2, 1160)
        tv = d - STARE
        left = clamp(1 - (lt - tv) / STARE) if lt > tv else 1.0
        ring(c, W / 2, 1760, 70, left, GOLD if left > .2 else RED)
        draw_text(c, str(max(0, math.ceil(left * STARE))), W / 2, 1788, 72, WHITE, shadow=False)
        return
    if sid == "s2":
        # imagen QUIETA: ladrillos + mano; si funciona, parece que se hincha
        for r_ in range(16):
            for k in range(7):
                x = (k * 170 + (85 if r_ % 2 else 0)) - 40
                rect(c, x, 760 + r_ * 70, 160, 60, 0xFF6B3A2A if (r_ + k) % 3 else 0xFF7C4632, 6)
        K.emoji(c, "✋", W / 2, 1160, 380)
        c.drawCircle(W / 2, 1160, 16, fill(RED))
        return
    if sid == "s3":
        # cascada de Foyers: agua que cae y rocas
        rect(c, 0, 760, W, 1000, 0xFF2E3B2E, 0)
        for i in range(60):
            r_ = random.Random(i)
            x = 380 + r_.uniform(0, 320); y = 760 + ((r_.uniform(0, 1000) + t * 900) % 1000)
            c.drawLine(x, y, x, y + 60, stroke(0xCCBFE6FF, 6))
        for (x, y, s) in ((240, 1000, 110), (840, 1180, 130), (200, 1450, 90), (880, 1550, 100)):
            c.drawOval(skia.Rect.MakeXYWH(x - s, y - s * .7, 2 * s, 1.4 * s), fill(0xFF5B5B5B))
        draw_text(c, "1834 · ESCOCIA", W / 2, 1690, 60, GOLD, outline=8)
        return
    spiral_field(c, t, W / 2, 1080, a=.35)
    draw_text(c, "¿SE MOVIÓ?", W / 2, 1000, 100, WHITE, outline=10)


V4804 = dict(slug="4804_ilusion_cascada_espiral", accent=GOLD, drone=0.0, scene=s_cascada, mood="misterio", music=0.02, voices=K.VOICES,
             steady=True, clean=True, send="A ALGUIEN QUE LO PRUEBE", rehook=("s2", "¡AHORA MIRA TU MANO!"),
             sfx=[("s2", .2, "bell", .2)], segs=[
    dict(id="h", who="nar", say="Mira el punto rojo quince segundos y, cuando te lo diga, mírate la mano.",
         cap="Mira el *PUNTO ROJO*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="No apartes la vista del punto. Aguanta.",
         cap="No apartes la *VISTA*", hold=STARE - 2.0),
    dict(id="s2", who="nar", cut=True, say="¡Ahora mírate la mano! ¿Ves cómo se mueve sola?",
         cap="¡Mírate la *MANO*!", hold=1.6),
    dict(id="s3", who="nar", cut=True, say="En mil ochocientos treinta y cuatro, un hombre miró una cascada en Escocia, y luego vio subir las rocas.",
         cap="*1834*: las rocas *SUBÍAN*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Comenta si se te movió, y mándaselo a alguien.",
         cap="¿Se te *MOVIÓ*? | Comenta *SÍ* o *NO*"),
])


def ov_cascada(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s3" and lt > 2.5:
        K.tag(c, W / 2, 1840, "ROBERT ADDAMS · CATARATAS DE FOYERS · 1834", lt - 2.5, accent=WHITE, size=26)


VIDEOS = {"4801": V4801, "4802": V4802, "4803": V4803, "4804": V4804}
OVS = {"4801": ov_bite, "4802": ov_memo2, "4803": ov_gordo, "4804": ov_cascada}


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
