"""Producción 01/12/2026 — RETO 10.000, día 2: 2 EXPLORAR en 2D (este archivo) + 2 EXPLOTAR en 3D (mito_azucar.py, serie_segundo.py)
+ CIUDAD marcador (ciudad_guion_3909_ciudad_340.py).
  3902 EXPLORAR · '¿QUÉ HARÍAS TÚ?' (dilema de dos opciones para comentar; formato no publicado en 7 días) + calendario: hoy es 1 de diciembre.
       ¿1 millón hoy o 1 céntimo que se duplica cada día hasta Nochevieja? Cálculo propio con assert: el día n vale 2^(n-1) céntimos.
       20 dic = 5.242,88 € · 24 dic = 83.886,08 € · 28 dic = 1.342.177,28 € (primer día > 1 millón; día de los Inocentes) · 31 dic = 10.737.418,24 €.
       VOZ NUEVA (A/B): core.VOICES_NEW.
  3903 EXPLORAR · RANKING TOP 5 con el nº 1 al final (formato no publicado en 7 días). '¿Qué animal mata a más personas al año?'
       Smithsonian Magazine (2014, 'Mosquitoes Kill More Humans Than Human Murderers Do', cifras que difundió Bill Gates en la Mosquito Week de 2014):
       'diseases mosquitoes carry kill 725,000'; 'Humans murder around 475,000 other people each year'; 'Snakes kill around 50,000'; 'dogs (mainly from
       rabies transmission) claim another 25,000 lives'; 'sharks, wolves ... kill fewer than 10'. Iconos: emoji Noto Color (motor v42, core.emoji).
       Voz: supertonic:4 (control del A/B)."""
import math, sys
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, hc
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80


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


def eur(cents, dec=False):
    e = cents / 100
    if dec:
        s = f"{e:,.2f}"
        return s.replace(",", "X").replace(".", ",").replace("X", ".") + " €"
    return f"{int(e):,}".replace(",", ".") + " €"


# ============================ 3902 ¿1 millón o 1 céntimo?
val = lambda n: 2 ** (n - 1)            # céntimos el día n de diciembre
MILLON = 100_000_000                    # 1 millón de euros en céntimos
assert val(20) == 524_288 and val(24) == 8_388_608 and val(28) == 134_217_728 and val(31) == 1_073_741_824
assert val(27) < MILLON < val(28)       # el 28 es el primer día por encima del millón


def day_at(sid, lt, d):
    if sid == "h":
        return 1
    if sid == "s1":
        return 1 + int(7 * ease_io((lt - .8) / max(.5, d - 1.2)))
    if sid == "s2":
        return 8 + int(12 * ease_io((lt - .2) / 1.6))
    if sid == "s3":
        return 20 + int(4 * ease_io(lt / 1.2)) if lt < d * .45 else 24 + int(4 * ease_io((lt - d * .45) / 1.4))
    return 28 + int(3 * ease_io(lt / 1.4)) if sid == "s4" else 31


def calendar(c, t, day, y0=720):
    """Calendario de diciembre 2026 (el 1 cae en martes): días ya pasados en dorado, hoy pulsando."""
    cw, ch = 118, 62; x0 = W / 2 - 3.5 * cw
    draw_text(c, "DICIEMBRE 2026", W / 2, y0, 44, WHITE)
    for i, l in enumerate("LMXJVSD"):
        draw_text(c, l, x0 + (i + .5) * cw, y0 + 56, 30, 0xFFB8C2DD, shadow=False)
    for n in range(1, 32):
        k = n + 0                     # 1 dic 2026 = martes → columna 1
        col, row = (k) % 7, (k) // 7
        x, y = x0 + col * cw, y0 + 80 + row * ch
        if n < day:
            rect(c, x + 6, y + 4, cw - 12, ch - 8, with_alpha(GOLD, .85), 10)
        elif n == day:
            a = .6 + .4 * math.sin(t * 8)
            rect(c, x + 6, y + 4, cw - 12, ch - 8, with_alpha(GREEN, a), 10)
        else:
            rect(c, x + 6, y + 4, cw - 12, ch - 8, 0x33FFFFFF, 10)
        if n in (24, 28, 31):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 6, y + 4, cw - 12, ch - 8), 10, 10), stroke(RED, 4))
        draw_text(c, str(n), x + cw / 2, y + ch / 2 + 12, 32, INK if n <= day else WHITE, shadow=False)


def coin(c, x, y, r, t, i=0):
    c.drawCircle(x, y, r, fill(0xFFD9A441)); c.drawCircle(x, y, r * .78, fill(0xFFF2C35A))
    c.drawCircle(x - r * .3, y - r * .3, r * .22, fill(0x88FFFFFF))


def s_centimo(c, t, P, V):
    sid, lt, d = seg(P, t)
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [0xFF0F2A1C, 0xFF07130D])))
    for i in range(26):   # luces de Navidad
        x = (i * 43) % W; y = 690 + 22 * math.sin(i * .9)
        on = .5 + .5 * math.sin(t * 4 + i)
        c.drawCircle(x, y, 7, fill(with_alpha([GOLD, RED, GREEN, CYAN][i % 4], .3 + .7 * on)))
    day = day_at(sid, lt, d)
    if sid == "h":
        # dos opciones: maletín del millón vs un céntimo solitario
        for j, (x, lab, col) in enumerate(((265, "1 MILLÓN HOY", GREEN), (815, "1 CÉNTIMO ×2", GOLD))):
            bob = 12 * math.sin(t * 3 + j * 2)
            if j == 0:
                K.glow(c, x, 1090, 260, GREEN, .35)
                rect(c, x - 200, 950 + bob, 400, 290, 0xFF2E6B3C, 26); rect(c, x - 70, 905 + bob, 140, 60, 0xFF1D4527, 16)
                for k in range(6):
                    rect(c, x - 165 + k * 8, 985 + k * 38 + bob, 330, 28, 0xFF7FD08A, 6)
                draw_text(c, "1.000.000 €", x, 1105 + bob, 44, WHITE)
            else:
                K.glow(c, x, 1095, 220, GOLD, .45)
                coin(c, x, 1095 + bob, 115, t)
                draw_text(c, "0,01 €", x, 1112 + bob, 50, INK, shadow=False)
            K.pill(c, x, 1360, lab, 50, bg=col, fg=INK, scale=1 + .04 * math.sin(t * 6 + j))
        draw_text(c, "VS", W / 2, 1125, 96, WHITE)
    else:
        calendar(c, t, day)
        v = val(day)
        # contador grande
        col = GREEN if v > MILLON else (GOLD if sid in ("s3", "s4", "cta") else WHITE)
        hc.big(c, eur(v, dec=v < 1000000), W / 2, 1320, 96 if v < 10 ** 9 else 92, col, 1.0, outline=12)
        draw_text(c, f"{day} DE DICIEMBRE", W / 2, 1400, 40, 0xFFB8C2DD)
        if sid == "s1":
            # monedas que se duplican: 1, 2, 4, 8… (hasta 64 en pantalla)
            n = min(64, v)
            for i in range(n):
                x = W / 2 + ((i % 16) - 7.5) * 52; y = 1500 + (i // 16) * 40
                coin(c, x, y, 20, t, i)
        if sid in ("s2", "s3", "s4", "cta"):
            # barra del céntimo frente a la barra del millón (escala lineal: el millón = 300 px)
            bx = 150; by = 1560; full = W - 300
            mill_w = full * .28
            rect(c, bx, by - 60, full, 26, 0x33FFFFFF, 13)
            rect(c, bx, by - 60, mill_w, 26, GREEN, 13)
            draw_text(c, "1 MILLÓN", bx + mill_w / 2, by - 76, 30, GREEN, shadow=False)
            cw_ = min(full, mill_w * v / MILLON)
            rect(c, bx, by, full, 26, 0x33FFFFFF, 13)
            rect(c, bx, by, max(26, cw_), 26, GOLD if v <= MILLON else RED, 13)
            if v > MILLON:
                draw_text(c, f"×{v / MILLON:.1f}".replace(".", ","), W - 150, by + 70, 44, RED)
        if sid == "s3" and day >= 28:
            K.pill(c, W / 2, 1460, "28 DIC: INOCENTES… Y NO ES BROMA", 40, bg=RED, fg=WHITE, scale=K.ease_back(K.prog(lt, d * .45 + 1.4, d * .45 + 1.7)))


V3902 = dict(slug="3902_millon_o_centimo", accent=GOLD, drone=0.02, scene=s_centimo, mood="epico", music=0.035, voices=K.VOICES_NEW,
             send="MÁNDASELO A TU AMIGO IMPACIENTE", dare=("s1", "PREGÚNTALE QUÉ ELIGE", 1840),
             rehook=("s2", "ESPERA… QUEDAN 11 DÍAS"), reveal=("s4", "EL FINAL"),
             sfx=[("h", .4, "bubble", .1), ("s1", 1.0, "tick", .12), ("s4", "e0.2", "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Un millón de euros hoy, o un céntimo que se duplica cada día hasta Nochevieja?",
         cap="¿*1 MILLÓN* o *1 CÉNTIMO*?", hold=0.3),
    dict(id="s1", who="nar", cut=True, say="Elige ya. Hoy es uno de diciembre, y el céntimo se duplica: dos, cuatro, ocho céntimos.",
         cap="Hoy, *1 de diciembre*: | *1 céntimo*", hold=0.3),
    dict(id="s2", who="nar", cut=True, say="El veinte de diciembre solo tienes cinco mil doscientos euros, y parece que has perdido.",
         cap="20 de diciembre: | solo *5.242 €*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="En Nochebuena ya son ochenta y tres mil, y el día veintiocho, el de los Inocentes, pasas el millón, y no es broma.",
         cap="El *28*: | pasas *EL MILLÓN*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y el treinta y uno, ese céntimo vale más de diez millones setecientos mil euros.",
         cap="31 de diciembre: | *10.737.418 €*", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="¿Y tú qué elegiste? Comenta millón o céntimo, y mándaselo a tu amigo más impaciente.",
         cap="¿Millón o céntimo? | *COMENTA*"),
])


# ============================ 3903 ranking: ¿qué animal mata más?
RANK = [(5, "🦈", "TIBURÓN", 10, "MENOS DE 10"), (4, "🐕", "PERRO", 25_000, "25.000"), (3, "🐍", "SERPIENTE", 50_000, "50.000"),
        (2, "🧍", "SER HUMANO", 475_000, "475.000"), (1, "🦟", "MOSQUITO", 725_000, "725.000")]
assert [r[3] for r in RANK] == sorted(r[3] for r in RANK)


def reveal_at(sid, lt, d):
    """Cuántos puestos están ya revelados y el instante de la última revelación."""
    if sid == "h":
        return 0, None
    if sid == "s1":
        return 1, lt - .9
    if sid == "s2":
        return 2, lt - .9
    if sid == "s3":
        return (3, lt - .9) if lt < d * .45 else (4, lt - d * .45)
    if sid == "s4":
        return 5, lt - .9
    return 5, 9


def s_ranking(c, t, P, V):
    sid, lt, d = seg(P, t)
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [0xFF101828, 0xFF05070D])))
    n, la = reveal_at(sid, lt, d)
    # escalera: 5 filas, la 1 arriba (en el gancho no se dibuja: solo los iconos girando y la interrogación)
    for i, (pos, em, name, num, lab) in enumerate(RANK if sid != "h" else []):
        y = 1500 - (5 - pos) * 150 - 0     # puesto 5 abajo (y=1500), puesto 1 arriba (y=900)
        y = 900 + (pos - 1) * 150
        shown = i < n
        rect(c, 90, y - 60, W - 180, 120, 0x22FFFFFF if not shown else 0x44FFFFFF, 22)
        draw_text(c, f"{pos}", 150, y + 22, 64, GOLD if pos == 1 else WHITE)
        if shown:
            k = 1.0 if (i < n - 1 or la is None) else ease_out(clamp(la / .5))
            K.emoji(c, em, 270, y, 92 * (.5 + .5 * k), alpha=k)
            draw_text(c, name, 330 + 210, y - 6, 42, WHITE, shadow=False)
            bw = (W - 520) * num / 725_000 * k
            rect(c, 340, y + 22, max(10, bw), 18, RED if pos <= 2 else GOLD, 9)
            draw_text(c, lab, W - 190, y - 6, 40, RED if pos <= 2 else GOLD, shadow=False)
        else:
            draw_text(c, "?", 270, y + 20, 70, 0x66FFFFFF, shadow=False)
    # revelación grande del puesto recién descubierto
    if la is not None and 0 <= la < 1.6 and n > 0:
        pos, em, name, num, lab = RANK[n - 1]
        a = 1 - ease_io((la - 1.0) / .6)
        s = K.ease_back(clamp(la / .35), 2.2)
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .55 * a)))
        K.glow(c, W / 2, 1150, 300, RED if pos <= 2 else GOLD, .7 * a)
        K.emoji(c, em, W / 2, 1150, 380 * s, alpha=a)
    if sid == "h":
        # gancho: los cinco iconos girando, el del medio con interrogación
        for j, em in enumerate(["🦈", "🐕", "🐍", "🧍", "🦟"]):
            ang = t * 1.2 + j * 2 * math.pi / 5
            K.emoji(c, em, W / 2 + 330 * math.cos(ang), 1150 + 220 * math.sin(ang), 170, alpha=.85)
        hc.big(c, "?", W / 2, 1210, 260, GOLD, 1.0, outline=14)


V3903 = dict(slug="3903_top5_animal_mata_mas", accent=GOLD, drone=0.02, scene=s_ranking, mood="misterio", music=0.035,
             send="MÁNDASELO AL QUE TEME A LOS TIBURONES", dare=("s1", "MÁNDASELO A QUIEN NO SE BAÑA", 1840),
             rehook=("s3", "ESPERA… EL Nº 2 ERES TÚ"), reveal=("s4", "EL Nº 1"),
             sfx=[("s1", .9, "click", .2), ("s2", .9, "click", .2), ("s4", .9, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Qué animal mata a más personas al año? El número uno no es el que piensas.",
         cap="¿Qué animal *MATA MÁS*?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Número cinco: el tiburón, que da pánico, y mata a menos de diez al año.",
         cap="5. Tiburón: | *menos de 10*", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Número cuatro: el perro, con unas veinticinco mil, sobre todo por la rabia.",
         cap="4. Perro: | *25.000*", hold=0.25),
    dict(id="s3", who="nar", cut=True, say="Tres: las serpientes, cincuenta mil. Y el número dos somos nosotros, con cuatrocientos setenta y cinco mil asesinatos.",
         cap="2. *EL SER HUMANO*: | 475.000", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y el número uno es el mosquito, con setecientas veinticinco mil muertes por lo que transmite.",
         cap="1. *EL MOSQUITO*: | 725.000", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien teme a los tiburones, y comenta cuál te da más miedo.",
         cap="¿Cuál te da miedo? | *COMENTA*"),
])


def ov_rank(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s4") and lt > 1.6:
        K.tag(c, W / 2, 1840, "SMITHSONIAN · DATOS DE BILL GATES, 2014", lt - 1.6, accent=WHITE, size=28)


VIDEOS = {"3902": V3902, "3903": V3903}


def make_scene(V):
    def scene(c, t, P):
        V["scene"](c, t, P, V)
        if V is V3903:
            ov_rank(c, t, P)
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
