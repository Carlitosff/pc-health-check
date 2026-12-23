"""Producción 23/12/2026 — primer día como @construimosunaciudad (prompt del 22/12: 2 reels al día, ciudad 10:00 + apuesta viral 17:30).
APUESTA 6101 · HERMANO de LA CITA DE NOCHEBUENA (19/12: 3.380 vistas, 28 envíos) y de la SUPERLUNA (16/12: 39 envíos): cambia UNA cosa → en vez de la cita,
  el PANEL DE SALIDAS con la hora a la que sale la Luna en cada ciudad (prometido el 22/12). Resultado útil para otra persona: su ciudad, su hora.
  Horas: tutiempo.net 19/12/2026 (Madrid 18:19, Barcelona 17:50, Sevilla 18:40, Bilbao 18:04, Las Palmas 18:48 hora canaria) + PyEphem para el resto
  (coincide con tutiempo a ±1 min). Azimut de salida ~53–60° (este-noreste). Luna llena 24/12 02:28 peninsular (IGN vía dxtadaptado/Democrata);
  'la más cercana y brillante de todo 2026' (El Independiente, 27/11/2026).
MEJORA DEL MOTOR (v64): `flap_board()` = panel de salidas de aeropuerto con letras que giran (split-flap) y fila resaltada; HANDLE nuevo en core/curio."""
import math, sys
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, snow
from dia_20261215 import town, moon_disc, night
from dia_20261218 import bar
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; AMBER = 0xFFFFB020; CYAN = 0xFF4DE3FF
CITIES = [("BARCELONA", "17:50"), ("PALMA", "17:55"), ("ZARAGOZA", "18:02"), ("BILBAO", "18:04"), ("VALENCIA", "18:08"),
          ("MADRID", "18:19"), ("A CORUÑA", "18:26"), ("MÁLAGA", "18:35"), ("SEVILLA", "18:40"), ("LAS PALMAS*", "18:48")]
assert [c[1] for c in CITIES] == sorted(c[1] for c in CITIES)
GLYPHS = "0123456789"
BX, BY, BW = 60, 770, W - 120
ROW = 84


def flap_board(c, t, settle, hot=None, k_in=1.0):
    """v64: panel de salidas. settle[i] = instante en que la fila i deja de girar (antes, cifras al azar que cambian 12 veces/s).
    hot = índice de fila resaltada (pulso dorado)."""
    c.save(); c.translate(0, 60 * (1 - k_in))
    rect(c, BX - 14, BY - 14, BW + 28, 120 + ROW * len(CITIES) + 40, 0xFF05070C, 36)
    rect(c, BX, BY, BW, 110, 0xFF141A26, 26)
    draw_text(c, "SALIDAS", BX + 40, BY + 76, 64, AMBER, align="left", shadow=False)
    draw_text(c, "🌕 JUE 24 DIC", BX + BW - 40, BY + 74, 50, WHITE, align="right", shadow=False)
    for i, (city, hh) in enumerate(CITIES):
        y = BY + 126 + i * ROW
        on = hot == i
        base = 0xFF1B2232 if i % 2 == 0 else 0xFF161C2A
        rect(c, BX, y, BW, ROW - 8, base, 14)
        if on:
            pu = .55 + .45 * math.sin(t * 8)
            rect(c, BX, y, BW, ROW - 8, with_alpha(GOLD, .28 + .2 * pu), 14)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(BX, y, BW, ROW - 8), 14, 14), stroke(GOLD, 5))
        draw_text(c, city, BX + 36, y + 58, 50, WHITE if not on else GOLD, align="left", shadow=False)
        done = t >= settle[i]
        txt = hh if done else "".join(GLYPHS[(int(t * 12) * 7 + i * 3 + j * 5) % 10] if ch != ":" else ":" for j, ch in enumerate(hh))
        # casillas de split-flap
        for j, ch in enumerate(txt):
            x = BX + BW - 300 + j * 56
            if ch == ":":
                draw_text(c, ":", x + 24, y + 58, 56, AMBER, shadow=False); continue
            rect(c, x, y + 8, 50, ROW - 24, 0xFF0A0D14, 8)
            rect(c, x, y + 8 + (ROW - 24) / 2 - 1, 50, 2, 0xFF000000)
            dy = 0 if done else 6 * math.sin(t * 40 + j)
            draw_text(c, ch, x + 25, y + 58 + dy, 54, AMBER if done else with_alpha(AMBER, .7), shadow=False)
    c.restore()


def s_lunas(c, t, P, V):
    sid, lt, d = seg(P, t); night(c, t); mid = W / 2
    tl = P["tl"]
    if sid == "h":
        moon_disc(c, 860, 700 - 30 * ease_io(clamp(lt / d)), 120)
        flap_board(c, t, [99] * len(CITIES), None, K.ease_back(clamp(t / .01 + .99), 1.2))
        bar(c, "¿Y EN TU CIUDAD?", 1790, 70, 0xFFB3121F, WHITE, 1.0)
        snow(c, t, 30, 7, .4); return
    if sid == "s1":
        a = tl["s1"][0]
        # se asientan de arriba abajo; el habla nombra Barcelona (0), Madrid (5) y Sevilla (8)
        settle = [a + .25 + .22 * i for i in range(len(CITIES))]
        hot = 0 if lt < d * .36 else (5 if lt < d * .7 else 8)
        moon_disc(c, 860, 670, 120)
        flap_board(c, t, settle, hot); snow(c, t, 30, 7, .4); return
    if sid == "s2":
        sweep = int((lt * 3.2) % len(CITIES))
        k = ease_io(clamp(lt / (d * .8)))
        moon_disc(c, 860, 670 - 20 * k, 120 + 30 * k)
        flap_board(c, t, [0] * len(CITIES), sweep)
        bar(c, "MIRA AL ESTE ↗", 1790, 70, GOLD, INK, clamp(lt / .3)); return
    # CTA: la ciudad con la Luna saliendo detrás (conexión con la ciudad)
    k = ease_io(clamp(lt / (d * .8)))
    moon_disc(c, mid, 1350 - 330 * k, 230)
    town(c, t, 1760, lit=.8)
    K.emoji(c, "📸", 250, 1560 + 10 * math.sin(t * 3), 130, rot=-10)
    K.emoji(c, "📸", 830, 1560 + 10 * math.sin(t * 3 + 1), 130, rot=10)


def ov_lunas(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s2") and lt > .4:
        K.tag(c, W / 2, 1860, "*HORA CANARIA · TUTIEMPO.NET Y EFEMÉRIDES · ±1 MIN", lt - .4, accent=WHITE, size=28)


V6101 = dict(slug="6101_hora_superluna_tu_ciudad", accent=GOLD, drone=0.02, scene=s_lunas, mood="luz", music=0.05, voices=K.VOICES,
             send="MÁNDASELO A QUIEN TIENES LEJOS", follow=False, rehook=None, sfx=[("s1", .25, "tick", .12), ("s1", .9, "tick", .12), ("s1", 1.6, "tick", .12), ("s1", 2.3, "tick", .12)],
             segs=[
    dict(id="h", who="nar", say="¿Sabes a qué hora sale mañana la superluna en tu ciudad?", cap="¿A qué hora sale | en *TU CIUDAD*?", hold=.1),
    dict(id="s1", who="nar", cut=True, say="Barcelona, la primera: a las seis menos diez. Madrid, a las seis y diecinueve. Sevilla, a las seis y cuarenta.", cap="Mañana, *JUEVES 24*", hold=.3),
    dict(id="s2", who="nar", cut=True, say="Busca la tuya y mira al este: es la luna llena más cercana del año.", cap="Mira al *ESTE*", hold=.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien tienes lejos, y quedad: cuando salga, foto los dos.", cap="Mándaselo a | *QUIEN TIENES LEJOS*"),
])

# ============================ 6102 APUESTA B (13:00) · ADAPTACIÓN DEL RADAR: 'Things we're leaving in 2026'
# Ref: https://www.tiktok.com/@tmcandrewsphotography/video/7719926822984600846 (1,2 M de vistas según Chatfuel 22/12). Se copia la mecánica
# (rótulo + lista, una cosa por corte, la última es el chiste) con texto y dibujo propios. CTA con persona concreta: 'a quien manda audios de 5 minutos'.
ITEMS = [("📱", "«AHORA TE CONTESTO»", "s1"), ("💪", "EL GIMNASIO SOLO EN ENERO", "s2"), ("🚗", "«ESTOY APARCANDO»", "s3"), ("🎤", "LOS AUDIOS DE 5 MINUTOS", "s4")]


def bin2026(c, t, fill_k, shake=0.0):
    """v64: papelera con '2026' donde caen las tarjetas."""
    x0, y0, w, h = 190, 1330, 700, 440
    dx = 8 * shake * math.sin(t * 40)
    c.save(); c.translate(dx, 0)
    path = skia.Path(); path.moveTo(x0, y0); path.lineTo(x0 + w, y0); path.lineTo(x0 + w - 70, y0 + h); path.lineTo(x0 + 70, y0 + h); path.close()
    c.drawPath(path, fill(0xFF2A3350)); c.drawPath(path, stroke(0xFF4B5680, 8))
    for i in range(5):
        xx = x0 + 120 + i * 115; c.drawLine(xx, y0 + 60, xx - 10 + i * 5, y0 + h - 40, stroke(0xFF1C2238, 10))
    rect(c, x0 - 30, y0 - 40, w + 60, 56, 0xFF4B5680, 20)
    rect(c, x0 + 150, y0 + 150, w - 300, 130, 0xFFFF2D55, 28)
    draw_text(c, "2026", W / 2 + dx * 0, y0 + 250, 110, WHITE, shadow=False)
    for i in range(int(fill_k)):
        K.emoji(c, ITEMS[i][0], x0 + 170 + i * 120, y0 - 60 + 10 * math.sin(t * 3 + i), 90, rot=-20 + 13 * i)
    c.restore()


def card(c, emo, txt, x, y, s, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -430, -110, 860, 220, with_alpha(WHITE, a), 36)
    K.emoji(c, emo, -330, 0, 130, alpha=a)
    draw_text(c, txt, 60, 22, 58 if len(txt) < 20 else 46, with_alpha(INK, a), shadow=False)
    c.restore()


def s_2026(c, t, P, V):
    sid, lt, d = seg(P, t); night(c, t)
    tl = P["tl"]
    done = sum(1 for e, x, s in ITEMS if t >= tl[s][1] - .35)
    if sid == "h":
        bin2026(c, t, 0)
        card(c, ITEMS[0][0], ITEMS[0][1], W / 2, 1000 + 14 * math.sin(t * 3), 1.0, .03 * math.sin(t * 2))
        return
    if sid in ("s1", "s2", "s3", "s4"):
        i = int(sid[1]) - 1; emo, txt, _ = ITEMS[i]
        k_in = K.ease_back(clamp(lt / .3), 1.4)
        drop = clamp((lt - (d - .55)) / .45)
        y = lerp(1000, 1450, drop * drop); s = lerp(1.0, .35, drop); a = 1 - .6 * drop
        bin2026(c, t, done, shake=clamp(1 - (lt - d + .1) / .3) if drop >= 1 else 0)
        draw_text(c, f"Nº {4 - i}", W / 2, 820, 90, GOLD)
        card(c, emo, txt, W / 2, y + 12 * math.sin(t * 3), k_in * s, .05 * math.sin(t * 2) + .6 * drop, a); return
    c.save(); c.translate(0, 160); bin2026(c, t, 4); c.restore()
    K.emoji(c, "🎤", W / 2, 950 + 20 * math.sin(t * 4), 220, rot=10 * math.sin(t * 3))
    for j in range(3):
        q = (t * .8 + j / 3) % 1; c.drawCircle(W / 2 + 160 + 90 * q, 900 - 60 * q, 14 * (1 - q) + 4, fill(with_alpha(GOLD, 1 - q)))


V6102 = dict(slug="6102_se_queda_en_2026", accent=0xFFFF2D55, drone=0.0, scene=s_2026, mood="luz", music=0.06, voices=K.VOICES,
             send="A QUIEN MANDA AUDIOS DE 5 MIN", follow=False, rehook=None,
             sfx=[("s1", "e0", "click", .2), ("s2", "e0", "click", .2), ("s3", "e0", "click", .2), ("s4", "e0", "click", .2)],
             segs=[
    dict(id="h", who="nar", say="Cosas que se quedan en dos mil veintiséis.", cap="Se quedan en *2026*", hold=.1),
    dict(id="s1", who="nar", cut=True, say="Decir ahora te contesto, y no contestar nunca.", cap="*AHORA TE CONTESTO*", hold=.15),
    dict(id="s2", who="nar", cut=True, say="Apuntarte al gimnasio, y solo ir en enero.", cap="*EL GIMNASIO*", hold=.15),
    dict(id="s3", who="nar", cut=True, say="Decir que estás aparcando, cuando sales de casa.", cap="*ESTOY APARCANDO*", hold=.15),
    dict(id="s4", who="nar", cut=True, say="Y la número uno: los audios de cinco minutos.", cap="Los audios de *5 MINUTOS*", hold=.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien te manda audios de cinco minutos.", cap="Mándaselo a | *QUIEN TE LOS MANDA*"),
])

VIDEOS = {"6101": V6101, "6102": V6102}
OVS = {"6101": ov_lunas}
no = lambda c, t, P: None


def make_scene(k, V):
    def scene(c, t, P):
        V["scene"](c, t, P, V); OVS.get(k, no)(c, t, P)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        for k, V in VIDEOS.items():
            vo = V["voices"]["nar"]; print(k, check_voice.check(V["segs"], speed=vo[1], voice=vo[0]), flush=True)
        print("FALLBACK", getattr(K.voice, "FALLBACK_USED", None)); raise SystemExit
    if arg == "dur":
        for k, V in VIDEOS.items():
            P = K.plan(V); print(k, round(P["total"], 1), {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    pv = None
    if len(sys.argv) > 2: pv = "auto" if sys.argv[2] == "p" else [float(x) for x in sys.argv[2].split(",")]
    for k in (list(VIDEOS) if arg == "all" else arg.split(",")):
        V = VIDEOS[k]; K.run(V, make_scene(k, V), OUT, preview=pv)
