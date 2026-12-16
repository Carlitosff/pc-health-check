"""Producción 16/12/2026 — RETO 10.000, día 17 (miércoles). Todo 2D salvo la ciudad. Voz: core.VOICES (= supertonicR:5) en todo
(Hugging Face sigue con 403 del proxy: Chatterbox/F5/XTTS imposibles).
CRUCE DE FRANJAS: las 10:00 y 17:30 llevaban siempre el EXPLOTAR y las 13:00/19:30 el EXPLORAR; hoy explorar va a 10:00 y explotar a 13:00.
MEJORA DEL DÍA (motor v57): `tone_hook()` = tonos puros programados (seno con rampas de 60 ms) que sustituyen a toda la mezcla mientras suenan,
  para pruebas de oído; `chat()` = conversación de grupo genérica que se escribe sola; `corona()` = eclipse total; y SLEIGH en la ciudad 3D.
  5401 EXPLORAR · PRUEBA DE OÍDO: 8, 10, 12,5 y 14 kHz. PMC8394048 (162 adultos sanos, audiometría calibrada): a 14 kHz responden el 100 % de
       21–30 años, 96 % 31–40, 79,5 % 41–50, 59 % 51–60 y 45,2 % 61–70. NO se usa 16 kHz: la compresión de audio de la app puede cortarlo.
  5402 EXPLOTAR · NOTICIA ÚTIL CON PLAN: compartir décimo (El Independiente/OCU 09/12/2026, Aragón Digital/Policía 10/11/2026, 101TV 01/12/2026).
  5403 EXPLOTAR · NOTICIA ÚTIL CON PLAN: eclipse total 02/08/2027 (IGN: ~10:50; Málaga 1 min 48 s, Cádiz 2 min 54 s, Melilla 4 min 34 s,
       Ceuta 4 min 48 s; siguiente total desde España, 2053).
  5404 EXPLORAR · EL CÁLCULO DE TU MADRE: Ministerio de Sanidad, Esperanzas de vida 2024: 23,8 años a los 65 (mujeres). 24 × 5 = 120 días ≈ 4 meses;
       + 12 findes × 2 = 29 días/año × 24 = 696 días ≈ 1,9 años (cálculo propio)."""
import math, sys, random, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; PINK = 0xFFFF7AB8
assert 24 * 5 == 120 and 24 * (5 + 24) == 696


# ============================ 5401 ¿HASTA QUÉ PITIDO OYES?
TONES = [("t1", 8000, "8.000", GREEN), ("t2", 10000, "10.000", CYAN), ("t3", 12500, "12.500", GOLD), ("t4", 14000, "14.000", PINK)]
TDUR = 1.7


def tone_hook(V):
    """v57: en la pausa de cada segmento de TONES suena un seno puro; el resto de la mezcla se apaga en esa ventana."""
    def extra(m, P):
        sr = K.SR; tt = np.arange(len(m.buf)) / sr
        for sid, f, _, _ in TONES:
            a = [s for s in P["segs"] if s["id"] == sid][0]["speech"][1] + .12
            g = np.clip(np.minimum((tt - a) / .06, (a + TDUR - tt) / .06), 0, 1)
            m.buf[:] = m.buf * (1 - np.clip(g * 3, 0, 1)) + .16 * g * np.sin(2 * np.pi * f * tt)
    return extra


def wave(c, t, f_vis, amp, col, y, w=8):
    p = skia.Path()
    for i in range(181):
        x = i / 180; yy = y + amp * math.sin(x * f_vis * 6.283 - t * 16) * math.sin(math.pi * x)
        p.moveTo(0, yy) if i == 0 else p.lineTo(x * W, yy)
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=with_alpha(col, .25), Style=skia.Paint.kStroke_Style, StrokeWidth=w * 4, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=col, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join))


AGES = [("21–30", 100), ("31–40", 96), ("41–50", 80), ("51–60", 59), ("61–70", 45)]


def s_ear(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0B1238, 0xFF05060F)
    for i in range(6):
        q = (t * .35 + i / 6) % 1
        c.drawCircle(W / 2, 1200, 160 + 620 * q, stroke(with_alpha(PURP, .30 * (1 - q)), 6))
    if sid in ("h", "s0"):
        wave(c, t, 7 + 3 * math.sin(t), 130, PINK, 1200, 10)
        s = 1 + .05 * math.sin(t * 7)
        K.glow(c, W / 2, 1190, 360, PURP, .7); K.emoji(c, "👂", W / 2, 1190, 430 * s, rot=5 * math.sin(t * 3))
        rect(c, 150, 1560, W - 300, 150, 0xF0B3121F, 40)
        K.emoji(c, "🔊", 250, 1635, 92 * s); draw_text(c, "ACTIVA EL SONIDO", 610, 1656, 62, WHITE, shadow=False)
        return
    for k, (s_, f, lab, col) in enumerate(TONES):
        if s_ == sid:
            sg = [x for x in P["segs"] if x["id"] == sid][0]; a = sg["speech"][1] + .12
            on = clamp((t - a) / .1) * clamp((a + TDUR - t) / .1)
            for j in range(4):
                x = 210 + j * 220; done = j < k; act = j == k
                c.drawCircle(x, 1640, 82, fill(TONES[j][3] if done or act else 0xFF1B2450)); c.drawCircle(x, 1640, 82, stroke(WHITE if act else 0x55FFFFFF, 7 if act else 4))
                draw_text(c, str(j + 1), x, 1672, 92, INK if done or act else 0xFF7C88C0, shadow=False)
            K.glow(c, W / 2, 1180, 430, col, .25 + .6 * on)
            wave(c, t, 6 + 6 * k, 12 + 190 * on, col, 1180, 10)
            draw_text(c, "¿LO OYES?" if on > .3 else f"PITIDO {k + 1}", W / 2, 890, 96, col, outline=12)
            draw_text(c, f"{lab} Hz", W / 2, 1480, 70, WHITE, outline=10)
            if on > .01:
                rect(c, 190, 1775, 700, 22, 0x44FFFFFF, 11); rect(c, 190, 1775, 700 * clamp((t - a) / TDUR), 22, col, 11)
            return
    if sid == "s2":
        draw_text(c, "¿QUIÉN OYE EL 4?", W / 2, 800, 66, GOLD, outline=10)
        for i, (lab, v) in enumerate(AGES):
            k = ease_out(clamp((lt - .25 - i * .42) / .6)); y = 860 + i * 165
            draw_text(c, lab, 175, y + 84, 56, WHITE, outline=8)
            rect(c, 310, y + 14, 640, 100, 0x33FFFFFF, 26)
            rect(c, 310, y + 14, max(52, 640 * v / 100 * k), 100, (GREEN, CYAN, GOLD, 0xFFFF9A3C, PINK)[i], 26)
            if k > .05:
                draw_text(c, f"{int(round(v * k))} %", 310 + max(52, 640 * v / 100 * k) - 85, y + 84, 54, INK, shadow=False)
        return
    if sid == "s3":
        K.emoji(c, "📱", W / 2 - 190, 1180, 330, rot=-8 + 3 * math.sin(t * 4)); K.emoji(c, "👂", W / 2 + 210, 1180, 300)
        for i in range(4):
            q = (t * 1.1 + i / 4) % 1; c.drawArc(skia.Rect(W / 2 - 100 - 130 * q, 1180 - 150 * q, W / 2 - 100 + 170 * q, 1180 + 150 * q), -45, 90, False, stroke(with_alpha(CYAN, 1 - q), 9))
        rect(c, 110, 1500, W - 220, 190, 0xF0101A3C, 36)
        draw_text(c, "JUEGO CASERO", W / 2, 1580, 66, GOLD, shadow=False); draw_text(c, "EL MÓVIL Y LA APP TAMBIÉN INFLUYEN", W / 2, 1654, 42, WHITE, shadow=False)
        return
    wave(c, t, 8, 90, PINK, 900); K.emoji(c, "👂", W / 2, 900, 270, rot=6 * math.sin(t * 4))


V5401 = dict(slug="5401_que_pitido_oyes", accent=PINK, drone=0.02, scene=s_ear, mood="misterio", music=0.03, voices=K.VOICES,
             send="A ALGUIEN MAYOR QUE TÚ", rehook=None, segs=[
    dict(id="h", who="nar", say="Hay un pitido que dejas de oír con la edad. ¿Tú lo oyes todavía?", cap="¿*OYES* este pitido?", hold=0.1),
    dict(id="t1", who="nar", cut=True, say="Son cuatro, cada vez más agudos. El primero es fácil.", cap="El 1, *FÁCIL*", hold=TDUR + .25),
    dict(id="t2", who="nar", cut=True, say="Ahora, el segundo.", cap="El *SEGUNDO*", hold=TDUR + .25),
    dict(id="t3", who="nar", cut=True, say="Con el tercero, ya falla gente.", cap="Aquí ya *FALLA GENTE*", hold=TDUR + .25),
    dict(id="t4", who="nar", cut=True, say="Y el cuarto es el de la edad.", cap="El de la *EDAD*", hold=TDUR + .25),
    dict(id="s2", who="nar", cut=True, say="En un estudio, el cuarto lo oían todos los veinteañeros, pero menos de la mitad de los mayores de sesenta.",
         cap="Mayores de 60: | *MENOS DE LA MITAD*", hold=0.5),
    dict(id="s3", who="nar", cut=True, say="Ojo, esto es un juego: el móvil y la aplicación también influyen.", cap="Es un *JUEGO*", hold=0.2),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a alguien mayor que tú, y comenta hasta cuál has llegado.", cap="¿Hasta cuál | *HAS LLEGADO*?"),
])


def ov_ear(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > .6:
        K.tag(c, W / 2, 1840, "ESTUDIO CON 162 ADULTOS · 14.000 Hz · PMC8394048", lt - .6, accent=WHITE, size=28)


# ============================ 5402 EL DÉCIMO COMPARTIDO
def decimo(c, x, y, s, t, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -300, -170, 612, 352, 0x66000000, 22); rect(c, -306, -176, 612, 352, 0xFFFFF3D6, 22)
    rect(c, -306, -176, 612, 66, 0xFF1F7A4A, 22); rect(c, -306, -130, 612, 20, 0xFF1F7A4A, 0)
    draw_text(c, "DÉCIMO DE EJEMPLO", 0, -126, 42, WHITE, shadow=False)
    draw_text(c, "00000", 60, 30, 138, 0xFF1A1A1A, shadow=False)
    K.emoji(c, "🎄", -228, -16, 120)
    draw_text(c, "SERIE 000 · FRACCIÓN 0", 0, 120, 42, 0xFF7A1F1F, shadow=False)
    c.restore()


def bubble(c, x, y, w, h, col, k, right=True):
    if k <= 0:
        return False
    s = K.ease_back(clamp(k), 1.6); ox = x + w if right else x
    c.save(); c.translate(ox, y + h); c.scale(s, s); c.translate(-ox, -(y + h)); rect(c, x, y + 6, w, h, 0x44000000, 34); rect(c, x, y, w, h, col, 34)
    return True


MSG = [("Décimo nº _____", "n"), ("Serie ___ · Fracción ___", "n"), ("Sorteo 22/12/2026", "n"),
       ("Lo guarda: nombre y DNI", "q"), ("Jugamos: nombres y DNI", "q"), ("Cada uno pone: ___ €", "q")]


def chat(c, t, top=720, bot=1800, title="DÉCIMO FAMILIA"):
    """v57: fondo de chat de grupo genérico (sin marca)."""
    rect(c, 40, top, W - 80, bot - top, 0xFF182238, 44); rect(c, 40, top, W - 80, 118, 0xFF26355A, 44); rect(c, 40, top + 70, W - 80, 48, 0xFF26355A)
    c.drawCircle(118, top + 60, 40, fill(GOLD)); K.emoji(c, "🎄", 118, top + 58, 52)
    draw_text(c, title, 470, top + 78, 52, WHITE, shadow=False)


def message(c, t, n, hi=None, y=930, x=110, w=860):
    """n = líneas escritas (decimal = la última a medias)."""
    h = 110 + 82 * len(MSG)
    rect(c, x, y + 8, w, h, 0x55000000, 34); rect(c, x, y, w, h, 0xFF1F6B55, 34)
    draw_text(c, "COPIA ESTO EN EL GRUPO", x + w / 2, y + 62, 46, GOLD, shadow=False)
    for i, (txt, grp) in enumerate(MSG):
        k = clamp(n - i)
        if k <= 0:
            break
        yy = y + 138 + i * 82
        if hi == grp:
            rect(c, x + 20, yy - 48, w - 40, 68, with_alpha(GOLD, .20 + .10 * math.sin(t * 6)), 16)
        shown = txt[:max(1, int(len(txt) * k))] + ("|" if k < 1 and int(t * 4) % 2 else "")
        f = K.font(50, K.TF_XBOLD); c.drawString(shown, x + 50, yy, f, fill(WHITE))


def s_dec(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF5B1020, 0xFF1C060C)
    for i in range(18):
        q = random.Random(i); yy = (q.uniform(0, H) + t * q.uniform(30, 70)) % H; c.drawCircle(q.uniform(0, W), yy, q.uniform(4, 12), fill(with_alpha(GOLD, .22)))
    if sid == "h":
        decimo(c, W / 2, 1130 + 10 * math.sin(t * 3), 1.42, t, -5 + 2 * math.sin(t * 2))
        s = 1 + .10 * abs(math.sin(t * 5)); c.save(); c.translate(W / 2, 1580); c.scale(s, s); rect(c, -330, -80, 660, 160, 0xFFB3121F, 40); draw_text(c, "¿DE QUIÉN ES?", 0, 28, 84, WHITE, shadow=False); c.restore()
        for j, (x, em) in enumerate(((170, "👵"), (430, "👨"), (650, "👩"), (910, "🧔"))):
            K.emoji(c, em, x, 800 + 14 * math.sin(t * 6 + j), 150)
        return
    if sid == "s1":
        chat(c, t)
        if bubble(c, 400, 890, 590, 400, 0xFF1F6B55, lt / .35):
            decimo(c, 695, 1090, .86, t); c.restore()
        for i, (tx, em, a) in enumerate((("¿Y yo cuánto jugaba?", "👨", 1.3), ("¡Yo también iba!", "👵", 2.4))):
            if bubble(c, 190, 1340 + i * 190, 690, 140, 0xFF2C3B60, (lt - a) / .3, False):
                draw_text(c, tx, 535, 1430 + i * 190, 54, WHITE, shadow=False); c.restore(); K.emoji(c, em, 122, 1410 + i * 190, 104)
        return
    if sid == "s2":
        chat(c, t, 720, 1800); message(c, t, .3 + 3.0 * clamp(lt / (d * .85)), "n"); return
    if sid == "s3":
        chat(c, t, 720, 1800); message(c, t, 3 + 3.0 * clamp(lt / (d * .72)), "q")
        k = K.ease_back(clamp((lt - d * .70) / .3), 1.8)
        if k > 0:
            c.save(); c.translate(W / 2, 1680); c.scale(k * (1 + .04 * math.sin(t * 8)), k); rect(c, -320, -58, 640, 116, GOLD, 58); K.emoji(c, "📸", -240, -2, 76); draw_text(c, "HAZ CAPTURA", 50, 20, 60, INK, shadow=False); c.restore()
        return
    if sid == "s4":
        chat(c, t)
        for i, (em, tx, a) in enumerate((("👵", "Sí, de acuerdo", .1), ("👨", "Sí, de acuerdo", .5), ("👩", "Sí, de acuerdo", .9))):
            if bubble(c, 190, 880 + i * 175, 560, 135, 0xFF2C3B60, (lt - a) / .3, False):
                draw_text(c, tx, 470, 966 + i * 175, 54, WHITE, shadow=False); c.restore(); K.emoji(c, em, 122, 948 + i * 175, 100); K.emoji(c, "✅", 830, 948 + i * 175, 84)
        if bubble(c, 300, 1440, 690, 250, 0xFF1F6B55, (lt - d * .5) / .35):
            K.emoji(c, "🧾", 400, 1560, 130); draw_text(c, "PAGO GUARDADO", 715, 1556, 54, WHITE, shadow=False); draw_text(c, "Bizum o transferencia", 715, 1626, 44, GOLD, shadow=False); c.restore()
        return
    if sid == "s5":
        sp = W / 2; rect(c, 0, 700, sp, H - 700, 0xFF145A3C); rect(c, sp, 700, sp, H - 700, 0xFF7A1420)
        sh = 10 * math.sin(t * 40)
        K.emoji(c, "⏱", sp / 2, 1060, 260, rot=10 * math.sin(t * 5)); draw_text(c, "HOY", sp / 2, 1330, 96, WHITE, outline=10); draw_text(c, "30 segundos", sp / 2, 1420, 60, GREEN, outline=8)
        K.emoji(c, "🤬", sp * 1.5 + sh, 1060, 260); draw_text(c, "DÍA 22", sp * 1.5, 1330, 96, WHITE, outline=10); draw_text(c, "bronca familiar", sp * 1.5, 1420, 60, GOLD, outline=8)
        for j in range(4):
            K.emoji(c, "💥", sp + 90 + j * 130, 1620 + 40 * math.sin(t * 9 + j * 2), 110)
        return
    decimo(c, W / 2, 900, .95, t, 3 * math.sin(t * 3))


V5402 = dict(slug="5402_decimo_compartido", accent=GOLD, drone=0.02, scene=s_dec, mood="luz", music=0.04, voices=K.VOICES,
             send="A QUIEN JUEGA CONTIGO", rehook=None,
             sfx=[("s1", .05, "bubble", .2), ("s1", 1.3, "bubble", .2), ("s1", 2.4, "bubble", .2), ("s4", .1, "bubble", .2), ("s4", .5, "bubble", .2), ("s4", .9, "bubble", .2)], segs=[
    dict(id="h", who="nar", say="¿Compartes un décimo de Navidad? Pues mandar la foto al grupo, no basta.", cap="La *FOTO* no basta", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Lo avisan la Policía y la OCU: la foto sola no demuestra quién juega, ni cuánto.", cap="No demuestra | *QUIÉN JUEGA*", hold=0.3),
    dict(id="s2", who="nar", cut=True, say="Escribe esto debajo de la foto: el número, la serie y la fracción.", cap="Escribe *ESTO*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Quién guarda el décimo, quiénes jugáis, con vuestro DNI, y cuánto pone cada uno.", cap="Quién *GUARDA* | y quién *JUEGA*", hold=1.0),
    dict(id="s4", who="nar", cut=True, say="Que todos contesten que sí, y guarda los justificantes del pago.", cap="Que todos digan *SÍ*", hold=0.3),
    dict(id="s5", who="nar", cut=True, say="Son treinta segundos hoy, o una bronca familiar el día veintidós.", cap="O hoy, o *BRONCA*", hold=0.2),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a la persona con la que compartes el décimo, antes de que se te olvide.", cap="Mándaselo a quien | *JUEGA CONTIGO*"),
])


def ov_dec(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > .6:
        K.tag(c, W / 2, 1850, "OCU (EL INDEPENDIENTE, 09/12) · POLICÍA (ARAGÓN DIGITAL, 10/11)", lt - .6, accent=WHITE, size=26)


# ============================ 5403 EL ECLIPSE DE 2027
def corona(c, x, y, r, t, k=1.0):
    """v57: Sol eclipsado. k = 1 totalidad (corona), k < 1 = parcial (disco solar asomando)."""
    if k >= .999:
        K.glow(c, x, y, r * 3.0, 0xFFBFD8FF, .75); K.glow(c, x, y, r * 1.75, 0xFFFFFFFF, .95)
        for i in range(46):
            an = i / 46 * 6.283 + .02 * math.sin(t + i); L = r * (1.45 + .55 * abs(math.sin(i * 2.7)) + .07 * math.sin(t * 2 + i)) * (1.2 if abs(math.cos(an)) > .7 else .95)
            p = skia.Path(); p.moveTo(x + math.cos(an - .06) * r * .98, y + math.sin(an - .06) * r * .98); p.lineTo(x + math.cos(an) * L, y + math.sin(an) * L); p.lineTo(x + math.cos(an + .06) * r * .98, y + math.sin(an + .06) * r * .98); p.close()
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=0x50F2F7FF, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)))
        c.drawCircle(x, y, r * 1.03, skia.Paint(AntiAlias=True, Color=WHITE, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7)))
        c.drawCircle(x, y, r, fill(0xFF04050C)); return
    K.glow(c, x, y, r * 2.6, 0xFFFFD36A, .8 * (1 - k) + .2); c.drawCircle(x, y, r, fill(0xFFFFE27A))
    c.save(); p = skia.Path(); p.addCircle(x, y, r); c.clipPath(p, True); c.drawCircle(x - 2.05 * r * (1 - k), y, r * 1.02, fill(0xFF0A0F24)); c.restore()


def beach(c, t, dark, base=1500):
    f = lambda a, b: K_mix(a, b, dark)
    rect(c, 0, base, W, 190, f(0xFF2E9CD6, 0xFF0B1B40))
    for i in range(7):
        yy = base + 16 + i * 25; x = (i * 190 + t * 40) % (W + 200) - 200; rect(c, x, yy, 170, 6, f(0x99FFFFFF, 0x557FA6FF), 3); rect(c, (x + 620) % (W + 200) - 200, yy, 130, 6, f(0x99FFFFFF, 0x557FA6FF), 3)
    rect(c, 0, base + 180, W, H, f(0xFFF2D49A, 0xFF2A2438))
    for x, col in ((150, 0xFFFF5A5F), (880, 0xFF4DE3FF)):
        cc = K_mix(col, 0xFF1A1A30, dark * .8); c.drawLine(x, base + 70, x + 14, base + 290, stroke(f(0xFFFFFFFF, 0xFF555570), 10))
        p = skia.Path(); p.addArc(skia.Rect(x - 130, base - 20, x + 130, base + 170), 180, 180); p.close(); c.drawPath(p, fill(cc))


def K_mix(a, b, k):
    f = lambda s: int(lerp((a >> s) & 255, (b >> s) & 255, clamp(k)))
    return f(24) << 24 | f(16) << 16 | f(8) << 8 | f(0)


def watcher(c, x, y, s, col, t):
    """persona de espaldas a contraluz mirando al cielo, con gafas de eclipse (cinta)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -70, 0, 140, 260, col, 50); c.drawCircle(0, -62, 62, fill(col)); rect(c, -64, -76, 128, 20, 0xFF6C7AB0, 6)
    c.restore()


CITIES = [("MÁLAGA", 108, "1 min 48 s", GOLD), ("CÁDIZ", 174, "2 min 54 s", CYAN), ("CEUTA", 288, "4 min 48 s", PINK)]


def s_ecl(c, t, P, V):
    sid, lt, d = seg(P, t)
    if sid == "h":
        vgrad(c, 0xFF050820, 0xFF3B2A55); stars(c, t, 70, 7, 1300, .9)
        corona(c, W / 2, 1060, 215, t); beach(c, t, 1.0)
        watcher(c, 430, 1600, 1.1, 0xFF0A0A16, t); watcher(c, 620, 1640, .95, 0xFF0A0A16, t)
        return
    if sid == "s1":
        k = ease_io(clamp((lt - .2) / (d * .72))); dk = clamp((k - .55) / .45) ** 2
        vgrad(c, K_mix(0xFF3FA9E8, 0xFF050820, dk), K_mix(0xFFBDE8FF, 0xFF4A3060, dk))
        if dk > .5:
            stars(c, t, 70, 7, 1300, (dk - .5) * 2)
        corona(c, W / 2, 1010, 170, t, k if k < .995 else 1.0); beach(c, t, dk)
        rect(c, 110, 1270, W - 220, 170, 0xE6080C20, 36); draw_text(c, "2 AGOSTO 2027", W / 2, 1346, 74, GOLD, shadow=False); draw_text(c, "HACIA LAS 10:50", W / 2, 1416, 54, WHITE, shadow=False)
        return
    if sid == "s2":
        vgrad(c, 0xFF050820, 0xFF2A1E48); stars(c, t, 90, 7, 1900, .7)
        for i, (nm, sec, lab, col) in enumerate(CITIES):
            k = ease_out(clamp((lt - (.1 + i * d * .27)) / 1.0)); y = 830 + i * 290
            if k <= 0:
                continue
            f = K.font(70, K.TF_XBOLD); c.drawString(nm, 90, y, f, fill(with_alpha(WHITE, k)))
            rect(c, 90, y + 30, 900, 110, 0x33FFFFFF, 30); rect(c, 90, y + 30, max(60, 900 * sec / 288 * k), 110, col, 30)
            draw_text(c, lab, 760 if i < 2 else 770, y - 2, 60, with_alpha(col, k), shadow=False)
            corona(c, 90 + max(60, 900 * sec / 288 * k), y + 85, 44, t)
        return
    if sid == "s3":
        vgrad(c, 0xFF050820, 0xFF2A1E48); stars(c, t, 90, 7, 1900, .7)
        corona(c, W / 2, 980, 150, t)
        k = ease_io(clamp((lt - .5) / (d * .6))); yr = int(lerp(2027, 2053, k))
        s = 1 + .12 * math.exp(-max(0, lt - .5 - d * .6) * 5) * (k >= 1)
        c.save(); c.translate(W / 2, 1440); c.scale(s, s); draw_text(c, str(yr), 0, 60, 290, GOLD if k < 1 else RED, outline=16); c.restore()
        draw_text(c, "EL SIGUIENTE TOTAL", W / 2, 1640, 62, WHITE, outline=10)
        return
    if sid == "s4":
        vgrad(c, 0xFF3FA9E8, 0xFFBDE8FF); beach(c, t, 0.0)
        for i, (em, tx, a) in enumerate((("📅", "LUNES 2 DE AGOSTO", .1), ("🏖", "RESERVA SITIO", d * .30), ("🕶", "GAFAS DE ECLIPSE ISO", d * .58))):
            k = K.ease_back(clamp((lt - a) / .4), 1.6)
            if k <= 0:
                continue
            y = 830 + i * 230; c.save(); c.translate(W / 2, y); c.scale(k, k); rect(c, -440, -90, 880, 180, 0xF0101A3C, 40)
            if i == 0:
                rect(c, -400, -60, 120, 124, WHITE, 18); rect(c, -400, -60, 120, 38, RED, 18); draw_text(c, "2", -340, 52, 84, INK, shadow=False)
            elif i == 2:
                corona(c, -350, 0, 34, t)
            else:
                K.emoji(c, em, -340, 0, 120)
            draw_text(c, tx, 75, 22, 56, WHITE if i < 2 else GOLD, shadow=False); c.restore()
        return
    vgrad(c, 0xFF050820, 0xFF3B2A55); stars(c, t, 70, 7, 1300, .9); corona(c, W / 2, 890, 125, t)


V5403 = dict(slug="5403_eclipse_2027", accent=GOLD, drone=0.02, scene=s_ecl, mood="epico", music=0.045, voices=K.VOICES,
             send="A QUIEN TE LLEVARÍAS", dare=("s2", "MÁNDASELO A QUIEN SE LO PERDIÓ", 1740), rehook=("s3", "Y SI TE LO PIERDES…"),
             sfx=[("s1", .1, "bell", .10), ("s4", .1, "click", .2)], segs=[
    dict(id="h", who="nar", say="¿Te perdiste el eclipse de agosto? Pues viene otro, y es más largo.", cap="Viene *OTRO ECLIPSE*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="El dos de agosto de dos mil veintisiete, en plena mañana, se hará de noche en el sur de España.",
         cap="De noche *EN PLENA MAÑANA*", hold=0.4),
    dict(id="s2", who="nar", cut=True, say="En Málaga, casi dos minutos. En Cádiz, casi tres. Y en Ceuta, casi cinco minutos a oscuras.",
         cap="Casi *CINCO MINUTOS*", hold=0.4),
    dict(id="s3", who="nar", cut=True, say="Después de ese, no habrá otro eclipse total desde España hasta dos mil cincuenta y tres.", cap="No hay otro | *HASTA 2053*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="Cae en lunes y en plena playa, así que reserva pronto, y compra gafas de eclipse homologadas.", cap="Reserva *PRONTO*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien te llevarías, y sígueme, que te aviso de todo lo que pase en el cielo.", cap="¿A quién | *TE LLEVARÍAS*?"),
])


def ov_ecl(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s3") and lt > .8:
        K.tag(c, W / 2, 1850, "INSTITUTO GEOGRÁFICO NACIONAL (IGN)", lt - .8, accent=WHITE, size=28)


# ============================ 5404 ¿CUÁNTAS NOCHEBUENAS TE QUEDAN CON TU MADRE?
def mum(c, x, y, s, t, wavek=0.0):
    """v57: madre de unos 65, moño gris, jersey granate, sonríe."""
    sk = 0xFFF2C49B; hr = 0xFFC9CDD6
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(0, -196 + 2 * math.sin(t * 2), 50, fill(hr))
    rect(c, -120, 20, 240, 270, 0xFF9A2338, 80); rect(c, -44, 10, 88, 50, sk, 24)
    an = -.9 - .35 * math.sin(t * 7) if wavek > 0 else 1.2
    c.drawLine(100, 80, 100 + 120 * math.cos(an), 80 + 120 * math.sin(an), stroke(0xFF9A2338, 46)); c.drawCircle(100 + 140 * math.cos(an), 80 + 140 * math.sin(an), 30, fill(sk))
    c.drawLine(-100, 80, -130, 210, stroke(0xFF9A2338, 46)); c.drawCircle(-132, 226, 30, fill(sk))
    hy = -70 + 3 * math.sin(t * 2.2)
    c.drawCircle(0, hy, 104, fill(hr)); c.drawOval(skia.Rect(-84, hy - 66, 84, hy + 98), fill(sk))
    p = skia.Path(); p.addArc(skia.Rect(-92, hy - 96, 92, hy + 30), 185, 170); p.close(); c.drawPath(p, fill(hr))
    bl = (t % 3.1) > 2.95
    for sx in (-34, 34):
        c.drawLine(sx - 12, hy + 12, sx + 12, hy + 12, stroke(INK, 6)) if bl else c.drawCircle(sx, hy + 10, 10, fill(INK))
        c.drawCircle(sx, hy + 10, 27, stroke(0xFF7A5230, 5)); c.drawCircle(sx * 1.5, hy + 46, 16, fill(0x55FF6A7A))
    c.drawLine(-8, hy + 8, 8, hy + 8, stroke(0xFF7A5230, 5))
    m = skia.Path(); m.addArc(skia.Rect(-34, hy + 24, 34, hy + 72), 15, 150); c.drawPath(m, stroke(0xFF8A2A2A, 8))
    c.restore()


def warm(c, t):
    vgrad(c, 0xFF2B1638, 0xFF6A2E2E)
    for i in range(14):
        x = 20 + i * 80; y = 735 + 24 * math.sin(i * 1.2); col = (RED, GOLD, GREEN, CYAN)[i % 4]
        K.glow(c, x, y, 34, col, .35 + .25 * math.sin(t * 3 + i * 2)); c.drawCircle(x, y, 12, fill(col))


def candle(c, x, y, s, t, i, on=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -17, -10, 34, 92, 0xFFFFF1DA if on > 0 else 0xFF6A5866, 8); c.drawLine(0, -10, 0, -22, stroke(0xFF3A2A20, 5))
    if on > 0:
        fl = 1 + .13 * math.sin(t * 11 + i * 1.7); K.glow(c, 0, -44, 74 * on, 0xFFFFA63A, .75 * on)
        p = skia.Path(); p.moveTo(0, -44 - 34 * fl); p.cubicTo(24, -44, 16, -20, 0, -20); p.cubicTo(-16, -20, -24, -44, 0, -44 - 34 * fl); p.close(); c.drawPath(p, fill(with_alpha(0xFFFFD36A, on)))
    c.restore()


def s_mum(c, t, P, V):
    sid, lt, d = seg(P, t)
    warm(c, t)
    if sid == "h":
        K.glow(c, W / 2, 1180, 480, 0xFFFFA63A, .5)
        mum(c, W / 2, 1230, 1.62, t, 1)
        rect(c, 0, 1640, W, 280, 0xFF4A1F1C)
        for i in range(6):
            candle(c, 130 + i * 164, 1620, 1.15, t, i)
        return
    if sid == "s1":
        mum(c, 270, 1180, 1.0, t)
        k = ease_out(clamp((lt - .4) / 1.6))
        draw_text(c, "HOY", 730, 900, 56, WHITE, outline=8); draw_text(c, "65 AÑOS", 730, 990, 90, GOLD, outline=10)
        draw_text(c, "DE MEDIA", 730, 1150, 56, WHITE, outline=8); draw_text(c, "+" + f"{23.8 * k:.1f}".replace(".", ","), 730, 1300, 170, GREEN, outline=12); draw_text(c, "años más", 730, 1380, 60, WHITE, outline=8)
        rect(c, 100, 1580, W - 200, 46, 0x33FFFFFF, 23); rect(c, 100, 1580, (W - 200) * 65 / 88.8, 46, GOLD, 23); rect(c, 100 + (W - 200) * 65 / 88.8, 1580, (W - 200) * 23.8 / 88.8 * k, 46, GREEN, 23)
        return
    if sid in ("s2", "s3"):
        n = 24 * clamp(lt / min(1.9, d * .6)) if sid == "s2" else 24
        for i in range(24):
            candle(c, 165 + (i % 6) * 150, 890 + (i // 6) * 185, 1.2, t, i, clamp(n - i))
        if sid == "s2":
            rect(c, 120, 1610, W - 240, 150, 0xF0140A18, 38); draw_text(c, f"{int(n)} NOCHEBUENAS", W / 2, 1708, 70, GOLD, shadow=False)
        else:
            a, b = clamp((lt - d * .30) / .4), clamp((lt - d * .62) / .4)
            rect(c, 90, 1590, W - 180, 190, 0xF0140A18, 38)
            draw_text(c, "24 × 5 días", W / 2 if b <= 0 else 330, 1708, 66, with_alpha(WHITE, a), shadow=False)
            if b > 0:
                draw_text(c, "= 120 DÍAS", 745, 1710, 78, with_alpha(RED, b), shadow=False)
        return
    if sid == "s4":
        n = 4
        for i in range(4):
            k = K.ease_back(clamp((lt - .15 - i * .28) / .35), 1.6)
            if k <= 0:
                continue
            x, y = 310 + (i % 2) * 460, 960 + (i // 2) * 400
            c.save(); c.translate(x, y + 5 * math.sin(t * 2 + i)); c.scale(k, k); rect(c, -190, -165, 380, 330, 0xFFFFF6E8, 34); rect(c, -190, -165, 380, 80, RED, 34); rect(c, -190, -115, 380, 30, RED)
            draw_text(c, f"MES {i + 1}", 0, -108, 50, WHITE, shadow=False)
            for q in range(30):
                c.drawCircle(-150 + (q % 7) * 50, -50 + (q // 7) * 46, 15, fill(0xFFE0A24A if (q + i * 30) / 120 < clamp((lt - .6) / (d * .6)) else 0xFFE4D8C8))
            c.restore()
        return
    if sid == "s5":
        k = ease_io(clamp((lt - .5) / (d * .62)))
        mum(c, 250, 1240, .95, t, 1)
        for i, (lab, days, col, kk) in enumerate((("AHORA", 120, RED, 1), ("+1 FINDE AL MES", 696, GREEN, k))):
            x = 610 + i * 250; h = 640 * days / 696 * kk; rect(c, x - 85, 1560 - h, 170, h, col, 24)
            draw_text(c, str(int(days * kk)), x, 1560 - h - 22, 84, WHITE, outline=10); draw_text(c, "días", x, 1620, 50, WHITE, outline=8)
        draw_text(c, "AHORA", 610, 1690, 42, RED, outline=8); draw_text(c, "+1 FINDE/MES", 860, 1690, 42, GREEN, outline=8)
        return
    mum(c, W / 2, 900, .72, t, 1)


V5404 = dict(slug="5404_nochebuenas_con_tu_madre", accent=GOLD, drone=0.02, scene=s_mum, mood="luz", music=0.05, voices=K.VOICES,
             send="A TU HERMANO O TU HERMANA", rehook=("s5", "PERO SE PUEDE CAMBIAR"), sfx=[("s2", .1, "bell", .10)], segs=[
    dict(id="h", who="nar", say="¿Cuántas Nochebuenas te quedan con tu madre? Se puede calcular.", cap="¿Cuántas *NOCHEBUENAS* os quedan?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Si hoy tiene sesenta y cinco años, la media en España dice que le quedan casi veinticuatro más.", cap="La media: *24 AÑOS* más", hold=0.3),
    dict(id="s2", who="nar", cut=True, say="Son veinticuatro Nochebuenas, y caben todas en esta pantalla.", cap="Caben *AQUÍ*", hold=0.6),
    dict(id="s3", who="nar", cut=True, say="Pero si vives lejos, y la ves cinco días al año, en total os quedan ciento veinte días.", cap="5 días al año: | *120 DÍAS*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="No son veinticuatro años juntos: son cuatro meses.", cap="Son *CUATRO MESES*", hold=0.8),
    dict(id="s5", who="nar", cut=True, say="La buena noticia: con un fin de semana más al mes, pasan a ser casi dos años.", cap="Un finde al mes: | *CASI 2 AÑOS*", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu hermano o a tu hermana, porque una llamada también cuenta.", cap="Una llamada | *TAMBIÉN CUENTA*"),
])


def ov_mum(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > .6:
        K.tag(c, W / 2, 1840, "MINISTERIO DE SANIDAD · MUJERES A LOS 65 AÑOS, 2024", lt - .6, accent=WHITE, size=28)


VIDEOS = {"5401": V5401, "5402": V5402, "5403": V5403, "5404": V5404}
OVS = {"5401": ov_ear, "5402": ov_dec, "5403": ov_ecl, "5404": ov_mum}


def make_scene(k, V):
    def scene(c, t, P):
        V["scene"](c, t, P, V)
        OVS[k](c, t, P)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        for k in (list(VIDEOS) if len(sys.argv) < 3 else sys.argv[2].split(",")):
            V = VIDEOS[k]; vo = V["voices"]["nar"]
            print(k, check_voice.check(V['segs'], speed=vo[1], voice=vo[0]), flush=True)
        print("FALLBACK", getattr(K.voice, "FALLBACK_USED", None))
        raise SystemExit
    if arg == "dur":
        for k, V in VIDEOS.items():
            P = K.plan(V); tot = P["total"]
            print(k, round(tot, 1), "AVISO: >35 s" if tot > 35 else "ok", {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    keys = list(VIDEOS) if arg == "all" else arg.split(",")
    pv = "auto" if len(sys.argv) > 2 else None
    for k in keys:
        K.run(VIDEOS[k], make_scene(k, VIDEOS[k]), OUT, preview=pv, extra_audio=tone_hook(VIDEOS[k]) if k == "5401" else None)
