"""Producción 30/11/2026 — RETO 10.000 (prompt de Carlos del 29/11): 2 EXPLORAR en 2D (este archivo) + 2 EXPLOTAR en 3D (mito_estornudo.py,
serie_aire.py) + CIUDAD marcador (ciudad_guion_3809_ciudad_325.py).
  3801 EXPLORAR · STORYTIME REAL CON GIRO (formato nuevo, monigote): Mehran Karimi Nasseri, 18 años en el aeropuerto de París.
       Wikipedia 'Mehran Karimi Nasseri': 'lived in the departure lounge of Terminal 1 at Charles de Gaulle Airport from 26 August 1988 until July 2006';
       'in 1988, his papers were lost when his briefcase was allegedly stolen'; 'granted residency in ... France in 1999'; 'he refused to sign the papers
       as they listed him as being Iranian (rather than British) and did not show his preferred name, "Sir, Alfred Mehran"'; 'Steven Spielberg's 2004
       film The Terminal'; 'died of a heart attack at Terminal 2F of Charles de Gaulle Airport' (12/11/2022). Al Jazeera 13/11/2022: 'He slept on a red
       plastic bench', 'writing in his diary, reading magazines', 'briefcase containing the refugee certificate was stolen at a Paris train station'.
       VOZ NUEVA (A/B): core.VOICES_NEW = Supertonic 3 sid 5, ritmo reel.
  3802 EXPLORAR · CALENDARIO + ESCALA: Lotería de Navidad (sorteo del 22 de diciembre). 100.000 números (00000–99999, El Debate 22/12/2025);
       Gordo 400.000 € al décimo, décimo 20 €, 40.000 € exentos y 20 % del resto → 72.000 € a Hacienda, 328.000 € netos (El Debate 22/12/2025;
       Okdiario 21/12/2024). Cálculo propio con assert: probabilidad 1/100.000 por décimo → espera media 100.000 sorteos (geométrica) = 100.000 años
       con un décimo al año; gasto 100.000 × 20 € = 2.000.000 €. Neandertales hace 100.000 años: vivieron hasta hace ~40.000 años (Smithsonian NMNH
       'Homo neanderthalensis': 'about 400,000 to 40,000 years ago'). Voz: supertonic:4 (control del A/B)."""
import math, sys
from fractions import Fraction as Fr
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, hc
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; BENCH = 0xFFE0342E


def seg(P, t):
    sg = K.seg_at(P, t)
    return sg["id"], t - sg["a"], sg["b"] - sg["a"]


def ease_io(x):
    x = clamp(x); return x * x * (3 - 2 * x)


def rect(c, x, y, w, h, col, r=0):
    if r:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), fill(col))
    else:
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill(col))


# ============================ 3801 el hombre del aeropuerto
Y0, Y1 = 1988, 2006


def terminal(c, t, night=0.0):
    """Terminal 1 por dentro: cristalera con aviones que pasan, suelo brillante y panel de salidas."""
    top = 0xFF0E1630 if night else 0xFF1B2C55
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [top, 0xFF0A0F1F])))
    # cristalera
    for i in range(7):
        x = -40 + i * 170 + (t * 6) % 170
        rect(c, x, 700, 150, 520, with_alpha(0xFF6FA8FF, .10 + .04 * math.sin(i)), 6)
        c.drawLine(x + 150, 700, x + 150, 1220, stroke(0x55AFC8FF, 6))
    # avión que pasa por fuera
    px = (t * 260) % (W + 900) - 450
    c.save(); c.translate(px, 860); c.scale(1.4, 1.4)
    p = skia.Path(); p.moveTo(-160, 0); p.lineTo(150, -6); p.quadTo(185, 0, 150, 10); p.lineTo(-150, 14); p.close()
    c.drawPath(p, fill(0x99DDE6F5))
    w = skia.Path(); w.moveTo(-10, 4); w.lineTo(-70, 70); w.lineTo(-40, 70); w.lineTo(40, 6); w.close(); c.drawPath(w, fill(0x88C8D2E6))
    tl = skia.Path(); tl.moveTo(-150, 2); tl.lineTo(-175, -45); tl.lineTo(-150, -45); tl.lineTo(-120, 0); tl.close(); c.drawPath(tl, fill(0x88C8D2E6))
    c.restore()
    # suelo
    rect(c, 0, 1220, W, H - 1220, 0xFF1A2238)
    for i in range(9):
        c.drawLine(0, 1240 + i * i * 9, W, 1240 + i * i * 9, stroke(0x22FFFFFF, 2))


def board(c, t, lt, line2, col=GOLD):
    """Panel de salidas con letras de persiana."""
    rect(c, 140, 720, W - 280, 150, 0xFF05070D, 14)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(140, 720, W - 280, 150), 14, 14), stroke(0xFF39415E, 5))
    draw_text(c, "PARÍS · TERMINAL 1", W / 2, 775, 40, 0xFFB8C2DD, shadow=False)
    shown = "".join(ch if (lt * 18 - i) > 3 or ch == " " else chr(65 + int(t * 40 + i * 7) % 26) for i, ch in enumerate(line2))
    draw_text(c, shown, W / 2, 845, 58, col, shadow=False)


def man(c, x, y, s, t, sit=1.0, alpha=1.0, pipe=True):
    """Monigote (decisión de Carlos 29/11: vuelven como una opción más). sit=1 sentado en el banco."""
    col = with_alpha(0xFFF5F5F5, alpha); sk = stroke(col, 12 * s)
    head = (x, y - 230 * s + 6 * s * math.sin(t * 2))
    c.drawCircle(head[0], head[1], 42 * s, fill(col))
    c.drawCircle(head[0] + 14 * s, head[1] - 6 * s, 5 * s, fill(with_alpha(INK, alpha)))
    neck = (x, y - 185 * s); hip = (x - 6 * s, y - 70 * s)
    c.drawLine(*neck, *hip, sk)
    knee = (hip[0] + lerp(10, 70, sit) * s, hip[1] + lerp(70, 4, sit) * s)
    foot = (knee[0] + lerp(-6, 6, sit) * s, knee[1] + lerp(70, 80, sit) * s)
    c.drawLine(*hip, *knee, sk); c.drawLine(*knee, *foot, sk)
    c.drawLine(hip[0], hip[1], knee[0] - 16 * s, knee[1] + 2 * s, sk); c.drawLine(knee[0] - 16 * s, knee[1] + 2 * s, foot[0] - 20 * s, foot[1], sk)
    hand = (x + 60 * s, y - 120 * s + 4 * s * math.sin(t * 3))
    c.drawLine(x, y - 165 * s, hand[0], hand[1], sk)
    c.drawLine(x, y - 165 * s, x - 40 * s, y - 100 * s, sk)
    if pipe:
        c.drawLine(head[0] + 34 * s, head[1] + 16 * s, head[0] + 70 * s, head[1] + 22 * s, stroke(with_alpha(0xFFC89B3C, alpha), 8 * s))
        for k in range(3):
            u = (t * .7 + k / 3) % 1
            c.drawCircle(head[0] + 74 * s + 20 * s * u, head[1] + 10 * s - 120 * s * u, (6 + 14 * u) * s, fill(with_alpha(0xFFFFFFFF, .25 * (1 - u) * alpha)))
    return hand


def bench(c, x, y, s):
    rect(c, x - 190 * s, y - 70 * s, 380 * s, 34 * s, BENCH, 10 * s)
    rect(c, x - 190 * s, y - 150 * s, 380 * s, 70 * s, 0xFFC42A26, 12 * s)
    for dx in (-160, 160):
        rect(c, x + dx * s - 8 * s, y - 40 * s, 16 * s, 40 * s, 0xFF8890A8)


def papers_pile(c, x, y, n, t):
    for i in range(n):
        off = 7 * math.sin(i * 1.7)
        rect(c, x + off - 60, y - 18 * (i + 1), 120, 16, [0xFFEDE6D2, 0xFFD9D1BB, 0xFFF4EFE0][i % 3], 3)


def year_at(P, t):
    a = P["tl"]["s1"][0]; b = P["tl"]["s5"][0] + 2.5
    return int(round(lerp(Y0, Y1, ease_io((t - a) / (b - a))))) if t > a else Y0


def doc(c, x, y, s, lt, signed=None):
    rect(c, x - 200 * s, y - 260 * s, 400 * s, 520 * s, 0xFFF7F3E8, 10 * s)
    draw_text(c, "RÉPUBLIQUE FRANÇAISE", x, y - 200 * s, 30 * s, INK, shadow=False)
    draw_text(c, "TITRE DE SÉJOUR", x, y - 150 * s, 38 * s, INK, shadow=False)
    for i in range(5):
        rect(c, x - 160 * s, y - 100 * s + i * 50 * s, 320 * s, 10 * s, 0xFFCFC8B4)
    draw_text(c, "NATIONALITÉ: IRANIENNE", x, y + 170 * s, 30 * s, RED, shadow=False)
    c.drawLine(x - 150 * s, y + 225 * s, x + 150 * s, y + 225 * s, stroke(0xFF8A8270, 3 * s))
    if signed is not None and signed > 0:
        k = ease_out(clamp(signed))
        c.drawLine(x - 230 * s, y - 280 * s, x - 230 * s + 460 * s * k, y - 280 * s + 560 * s * k, stroke(RED, 22 * s))
        c.drawLine(x + 230 * s, y - 280 * s, x + 230 * s - 460 * s * k, y - 280 * s + 560 * s * k, stroke(RED, 22 * s))


def s_airport(c, t, P, V):
    sid, lt, d = seg(P, t)
    yr = year_at(P, t)
    night = 1.0 if sid in ("s5", "cta") else 0.0
    terminal(c, t, night)
    bx, by = W / 2 + 40, 1460
    if sid == "h":
        board(c, t, lt + 2, "18 AÑOS AQUÍ", GOLD)
        bench(c, bx, by, 1.15); man(c, bx - 40, by - 60, 1.15, t)
        papers_pile(c, bx + 260, by, 9, t)
        K.pill(c, W / 2, 1000, "1988 → 2006", 64, bg=RED, fg=WHITE, scale=1 + .04 * math.sin(t * 6))
    elif sid == "s1":
        board(c, t, lt, "SIN PAPELES", RED)
        k = ease_io((lt - .4) / 1.4)
        man(c, lerp(-120, bx - 40, k), by - 60, 1.15, t, sit=0.0)
        # maletín que desaparece
        a = 1 - clamp((lt - 2.6) / .8)
        if a > 0:
            rect(c, 700, 1100, 200, 140, with_alpha(0xFF6B4423, a), 12)
            rect(c, 765, 1075, 70, 30, with_alpha(0xFF4A2E16, a), 8)
        if lt > 2.6:
            K.pill(c, 800, 1170, "ROBADO", 52, bg=RED, fg=WHITE, scale=K.ease_back(K.prog(lt, 2.6, 2.9)))
    elif sid in ("s2", "s3"):
        board(c, t, lt, f"AÑO {yr}", GOLD)
        bench(c, bx, by, 1.15)
        man(c, bx - 40, by - 60, 1.15, t)
        papers_pile(c, bx + 260, by, 2 + (yr - Y0), t)
        if sid == "s3":
            K.pill(c, W / 2, 1000, "DIARIO · REVISTAS · PIPA", 46, bg=0xEE000000, fg=WHITE)
    elif sid == "s4":
        board(c, t, lt, "1999", GREEN)
        doc(c, W / 2, 1180, .95, lt, signed=(lt - (d - 2.2)) / .5 if lt > d - 2.2 else None)
        if lt > d - 1.6:
            K.pill(c, W / 2, 1560, "NO FIRMÓ", 64, bg=RED, fg=WHITE, scale=K.ease_back(K.prog(lt, d - 1.6, d - 1.3)))
    elif sid == "s5":
        board(c, t, lt, "2004 · 2006 · 2022", GOLD)
        bench(c, bx, by, 1.15)
        if lt < d * .45:
            man(c, bx - 40, by - 60, 1.15, t)
            # claqueta de la película
            rect(c, 170, 960, 330, 220, 0xFF15151A, 10)
            for i in range(6):
                p = skia.Path(); x = 170 + i * 56; p.moveTo(x, 930); p.lineTo(x + 30, 930); p.lineTo(x + 56, 960); p.lineTo(x + 26, 960); p.close()
                c.drawPath(p, fill(WHITE if i % 2 else 0xFF15151A))
            draw_text(c, "LA TERMINAL", 335, 1060, 44, WHITE, shadow=False)
            draw_text(c, "2004", 335, 1130, 44, GOLD, shadow=False)
        else:
            g = .5 + .5 * math.sin(t * 2)
            K.glow(c, bx - 40, by - 220, 180, GOLD, .25 + .1 * g)
            K.pill(c, W / 2, 1000, "12/11/2022 · TERMINAL 2F", 46, bg=0xEE000000, fg=GOLD)
    else:  # cta
        board(c, t, lt, "¿HABRÍAS FIRMADO?", GOLD)
        bench(c, bx, 1640, .8)


V3801 = dict(slug="3801_storytime_aeropuerto", accent=GOLD, drone=0.02, scene=s_airport, mood="misterio", voices=K.VOICES_NEW,
             send="MÁNDASELO A QUIEN VIAJE EN NAVIDAD", dare=("s2", "MÁNDASELO A TU VIAJERO", 1840),
             rehook=("s4", "ESPERA… LO MÁS RARO"),
             sfx=[("s1", "e0.2", "click", .15), ("s4", "e0.1", "tick", .2)], segs=[
    dict(id="h", who="nar", say="Este hombre vivió dieciocho años en un aeropuerto, y cuando pudo irse, no quiso.",
         cap="*18 AÑOS* en un aeropuerto", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="En mil novecientos ochenta y ocho llegó a París sin papeles: le robaron el maletín.",
         cap="París, *1988*: | *SIN PAPELES*", hold=0.15),
    dict(id="s2", who="nar", cut=True, say="No podía entrar ni irse, así que vivió en la terminal uno, en un banco rojo.",
         cap="Su casa: | un *BANCO ROJO*", hold=0.15),
    dict(id="s4", who="nar", cut=True, say="En mil novecientos noventa y nueve le dieron los papeles, y no los firmó, porque no ponía su nombre: Sir Alfred.",
         cap="*1999*: tiene los papeles… | y *NO LOS FIRMA*", hold=0.3),
    dict(id="s5", who="nar", cut=True, say="Su historia inspiró La Terminal, de Spielberg. Y en dos mil veintidós, murió en ese mismo aeropuerto.",
         cap="Murió en el *MISMO AEROPUERTO*", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="¿Tú habrías firmado? Déjame un sí o un no, y mándaselo a alguien que viaje en Navidad.",
         cap="¿Tú habrías firmado? | *COMENTA SÍ O NO*"),
])


# ============================ 3802 lotería de Navidad
NUMS, PREMIO, DECIMO, EXENTO, TIPO = 100_000, 400_000, 20, 40_000, Fr(20, 100)
HACIENDA = (PREMIO - EXENTO) * TIPO
NETO = PREMIO - HACIENDA
ESPERA = 1 / Fr(1, NUMS)            # media de una geométrica con p = 1/100.000
GASTO = ESPERA * DECIMO
assert HACIENDA == 72_000 and NETO == 328_000 and ESPERA == 100_000 and GASTO == 2_000_000


def fmt(n):
    return f"{int(n):,}".replace(",", ".")


def bombo(c, cx, cy, r, t, gold=False):
    c.drawCircle(cx, cy, r, fill(0x2AFFFFFF)); c.drawCircle(cx, cy, r, stroke(0xFFE8C66A, 10))
    rng = np.random.default_rng(3)
    for i in range(46):
        a = rng.uniform(0, 2 * math.pi) + t * (1.2 + .4 * (i % 3)); rr = r * .78 * math.sqrt(rng.uniform(.05, 1))
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a) * .9 + 10 * math.sin(t * 7 + i)
        c.drawCircle(x, y, 17, fill(0xFFF0E6C8)); c.drawCircle(x - 5, y - 5, 5, fill(0x88FFFFFF))
    for k in range(8):
        a = t * 1.2 + k * math.pi / 4
        c.drawLine(cx, cy, cx + r * math.cos(a), cy + r * math.sin(a), stroke(0x33E8C66A, 4))
    rect(c, cx - 14, cy + r, 28, 120, 0xFF8A6A2A); rect(c, cx - 120, cy + r + 110, 240, 26, 0xFF8A6A2A, 8)


def ticket(c, cx, cy, s, num, t):
    rect(c, cx - 300 * s, cy - 150 * s, 600 * s, 300 * s, 0xFFF3E9CF, 16 * s)
    rect(c, cx - 300 * s, cy - 150 * s, 600 * s, 60 * s, 0xFF2E6B3C, 16 * s)
    draw_text(c, "SORTEO DE NAVIDAD · 22 DIC", cx, cy - 108 * s, 30 * s, WHITE, shadow=False)
    draw_text(c, num, cx, cy + 60 * s, 120 * s, 0xFF8E1B1B, shadow=False)
    draw_text(c, "20 €", cx + 220 * s, cy + 125 * s, 30 * s, INK, shadow=False)


def dot_grid(c, t, lt, zoom):
    """100.000 números = 316 × 317 puntos (assert); uno solo dorado."""
    n, cols = NUMS, 316
    rows = math.ceil(n / cols); assert cols * rows >= n and cols * (rows - 1) < n
    gx, gy = 211, 173                       # posición del Gordo en la rejilla
    side = 900 * zoom; cell = side / cols
    ox = W / 2 - side / 2 if zoom <= 1 else W / 2 - (gx + .5) * cell
    oy = 1150 - side / 2 if zoom <= 1 else 1150 - (gy + .5) * cell
    c.save(); c.clipRect(skia.Rect.MakeXYWH(60, 720, W - 120, 860))
    if cell < 6:  # por debajo de 6 px los puntos hacen muaré: bloque con grano
        rect(c, ox, oy, side, rows * cell * (n / (cols * rows)), 0xFF7A8AB8)
        # textura de puntos aproximada (ruido) para que se lea como 'muchísimos'
        rng = np.random.default_rng(1)
        for _ in range(900):
            x, y = rng.uniform(0, side), rng.uniform(0, side)
            c.drawCircle(ox + x, oy + y, 1.6, fill(0x66FFFFFF))
    else:
        i0, i1 = max(0, int((60 - ox) / cell)), min(cols, int((W - 60 - ox) / cell) + 1)
        j0, j1 = max(0, int((720 - oy) / cell)), min(rows, int((1580 - oy) / cell) + 1)
        for j in range(j0, j1):
            for i in range(i0, i1):
                if j * cols + i < n:
                    c.drawCircle(ox + (i + .5) * cell, oy + (j + .5) * cell, cell * .36, fill(0xFF7A8AB8))
    gxp, gyp = ox + (gx + .5) * cell, oy + (gy + .5) * cell
    K.glow(c, gxp, gyp, 60 + 30 * math.sin(t * 6), GOLD, .9)
    c.drawCircle(gxp, gyp, max(5, cell * .42), fill(GOLD))
    c.restore()


def money(c, cx, cy, amount, col, label, k=1.0):
    h = 420 * amount / PREMIO * k
    for i in range(int(h / 14)):
        rect(c, cx - 110 + 3 * math.sin(i), cy - 14 * (i + 1), 220, 12, col, 3)
    draw_text(c, label, cx, cy + 60, 44, WHITE)


def s_loteria(c, t, P, V):
    sid, lt, d = seg(P, t)
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [0xFF2A0F14, 0xFF0D0710])))
    for i in range(30):   # luces de Navidad
        x = (i * 37) % W; y = 700 + 30 * math.sin(i * .9)
        on = .5 + .5 * math.sin(t * 4 + i)
        c.drawCircle(x, y, 8, fill(with_alpha([GOLD, RED, GREEN, CYAN][i % 4], .4 + .6 * on)))
    if sid == "h":
        bombo(c, W / 2, 1110, 260, t)
        K.pill(c, W / 2, 1520, "¿CUÁNTOS AÑOS?", 60, bg=GOLD, fg=INK, scale=1 + .04 * math.sin(t * 6))
    elif sid == "s1":
        z = 1 + 30 * ease_io((lt - 1.2) / max(.5, d - 1.6))
        dot_grid(c, t, lt, z)
        K.pill(c, W / 2, 1560, "100.000 NÚMEROS · 1 GORDO", 48, bg=0xEE000000, fg=GOLD)
    elif sid == "s2":
        k = ease_out(clamp((lt - .6) / max(.5, d - 1.2)))
        ticket(c, W / 2, 920, .9, f"{(int(t * 12) * 7919) % 100000:05d}" if k < .999 else "?????", t)
        hc.big(c, fmt(round(k * 100000)), W / 2, 1300, 150, GOLD if k >= .999 else WHITE, 1.0, outline=12)
        draw_text(c, "AÑOS (DE MEDIA)", W / 2, 1400, 46, WHITE)
        K.pill(c, W / 2, 1560, "1 DÉCIMO CADA NAVIDAD", 46, bg=0xEE000000, fg=WHITE)
    elif sid == "s3":
        # línea del tiempo: hoy ← 100.000 años → neandertales
        k = ease_io((lt - .3) / 2.2)
        c.drawLine(120, 1100, W - 120, 1100, stroke(0xFF7A8AB8, 10))
        draw_text(c, "HOY", W - 140, 1180, 44, GOLD)
        draw_text(c, "−100.000", 160, 1180, 40, WHITE)
        x = lerp(W - 140, 160, k)
        c.drawCircle(x, 1100, 22, fill(GOLD))
        if k > .95:
            # neandertal (monigote robusto con lanza)
            s = 1.0; bx = 260; by = 1050
            c.drawCircle(bx, by - 230, 50, fill(0xFFC9A27A))
            c.drawLine(bx, by - 180, bx, by - 60, stroke(0xFF8B5A2B, 34)); c.drawLine(bx, by - 60, bx - 40, by, stroke(0xFFC9A27A, 16)); c.drawLine(bx, by - 60, bx + 40, by, stroke(0xFFC9A27A, 16))
            c.drawLine(bx + 40, by - 260, bx + 60, by + 10, stroke(0xFFB08050, 8))
            K.pill(c, W / 2, 1400, "AÚN HABÍA NEANDERTALES", 50, bg=0xEE000000, fg=GOLD, scale=K.ease_back(K.prog(lt, 2.6, 2.9)))
    elif sid == "s4":
        k1 = ease_out(clamp((lt - .3) / 1.0)); k2 = ease_out(clamp((lt - 2.0) / 1.0))
        money(c, 300, 1350, NETO + HACIENDA * (1 - k2), GREEN, f"{fmt(PREMIO - HACIENDA * k2)} €", k1)
        if k2 > 0:
            money(c, 780, 1350, HACIENDA, RED, "HACIENDA", k2)
        if lt > d * .6:
            K.pill(c, W / 2, 1560, f"GASTADO: {fmt(GASTO)} €", 54, bg=RED, fg=WHITE, scale=K.ease_back(K.prog(lt, d * .6, d * .6 + .3)))
        if lt > 1.0:
            K.tag(c, W / 2, 1840, "40.000 € EXENTOS · 20 % DEL RESTO", lt - 1.0, accent=WHITE, size=30)
    else:
        bombo(c, W / 2, 900, 150, t)


V3802 = dict(slug="3802_loteria_navidad", accent=GOLD, drone=0.02, scene=s_loteria, mood="epico", music=0.035,
             send="MÁNDASELO AL QUE COMPRA 10 DÉCIMOS", dare=("s2", "MÁNDASELO AL DE LA LOTERÍA", 1840),
             rehook=("s3", "ESPERA… MIRA DESDE CUÁNDO"), reveal=("s2", "LA RESPUESTA"),
             sfx=[("h", .5, "bubble", .1), ("s2", "e0.3", "tick", .15)], segs=[
    dict(id="h", who="nar", say="¿Cuántos años tendrías que jugar para que te toque el Gordo de Navidad?",
         cap="¿Cuántos años hasta *EL GORDO*?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Hay cien mil números distintos, y solo uno de ellos es el Gordo.",
         cap="*100.000* números, | solo *1* Gordo", hold=0.3),
    dict(id="s2", who="nar", cut=True, say="Si compras un décimo cada Navidad, de media tendrías que esperar cien mil años.",
         cap="De media: | *100.000 AÑOS*", hold=0.4),
    dict(id="s3", who="nar", cut=True, say="Para eso tendrías que haber empezado a jugar cuando todavía había neandertales.",
         cap="Empezaste con | los *NEANDERTALES*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y el premio son cuatrocientos mil euros, pero Hacienda se queda setenta y dos mil, y ya te habrías gastado dos millones en décimos.",
         cap="Te quedan *328.000 €* | y gastaste *2 MILLONES*", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Aun así, ¿vas a comprar este año? Déjame un sí o un no en los comentarios, y mándaselo al que compra diez décimos.",
         cap="¿Este año compras? | *COMENTA SÍ O NO*"),
])

VIDEOS = {"3801": V3801, "3802": V3802}


def make_scene(V):
    def scene(c, t, P):
        V["scene"](c, t, P, V)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        for k, V in VIDEOS.items():
            vo = V.get("voices", {}).get("nar")
            print(k, check_voice.check(V['segs'], speed=vo[1] if vo else 1.1, voice=vo[0] if vo else None))
        raise SystemExit
    if arg == "dur":
        for k, V in VIDEOS.items():
            P = K.plan(V); print(k, round(P["total"], 1), {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    keys = list(VIDEOS) if arg == "all" else arg.split(",")
    pv = "auto" if len(sys.argv) > 2 else None
    for k in keys:
        V = VIDEOS[k]
        K.run(V, make_scene(V), OUT, preview=pv)
