"""3804 SERIE 3D (aire.js): ¿Y si la Tierra se quedara sin atmósfera? Parte 27 de ¿QUÉ PASARÍA SI…? (prometida en la 26). EXPLOTAR (la serie 3D es
el formato con más envíos/1.000 de los últimos 7 días). VOZ NUEVA del A/B (core.VOICES_NEW).
Fuentes: Royal Museums Greenwich, 'Why is the sky blue?': 'tiny air molecules cause it to scatter' (Rayleigh); 'If you were standing on the Moon, the sky
wouldn't appear to have any colour except black'; 'Because of the lack of an atmosphere, sunlight isn't scattered, so whether it's daytime or nighttime
on the Moon, the sky appears black'. Astronomy, feb-2015 (Geoff Chester, US Naval Observatory): 'no atmosphere ... nothing to scatter photons'.
Energy Education (Univ. de Calgary), 'Earth Temperature without GHGs': '-18°C', 'approximately 15°C average temperature on the Earth with the
greenhouse effect' (UCAR da -20 °C con otro albedo: el guion dice 'unos'). Sonido: necesita un medio (física básica).
DESCARTADO por no verificarlo en fuente con nombre: 'el mar herviría'."""
import sys
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, v3d_run
from core import W, H, WHITE
GOLD = 0xFFFFC23A; CYAN = 0xFF8FD0FF; RED = 0xFFFF6A4A; GREEN = 0xFF4ADE80
T_NOW, T_NOGHG = 15, -18
V = dict(slug="3804_tierra_sin_atmosfera", accent=GOLD, drone=0.03, mood="misterio", badge="¿QUÉ PASARÍA SI…? · PARTE 27", voices=K.VOICES_NEW,
         send="MÁNDASELO A QUIEN SIEMPRE TIENE FRÍO", dare=("s1", "PREGÚNTALE QUÉ NOTARÍA PRIMERO", 1840),
         rehook=("s2", "ESPERA… ESCUCHA"), hush="s2",
         segs=[
    dict(id="h", who="nar", say="¿Y si la Tierra se quedara sin atmósfera? Mira el cielo.",
         cap="¿Una Tierra *SIN AIRE*?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="A mediodía, el cielo se vuelve negro y salen las estrellas, porque el azul lo pinta el aire, como en la Luna.",
         cap="Cielo *NEGRO* | a mediodía", hold=0.3),
    dict(id="s2", who="nar", cut=True, say="Y aunque gritaras, nadie te oiría, porque sin aire el sonido no tiene por dónde viajar.",
         cap="Gritas… | y *NO SE OYE NADA*", hold=1.2),
    dict(id="s4", who="nar", cut=True, say="Y sin el efecto invernadero, la temperatura media del planeta caería de quince grados a unos dieciocho bajo cero.",
         cap="De *15 °C* | a unos *−18 °C*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Comenta qué notarías primero, y sígueme, porque en la parte veintiocho la Tierra deja de girar un segundo, y es peor de lo que crees.",
         cap="Parte 28: la Tierra | *SE PARA 1 SEGUNDO*"),
])


def overlay(c, t, P):
    sg = K.seg_at(P, t); sid = sg["id"]; lt = t - sg["a"]; d = sg["b"] - sg["a"]
    if sid == "s1" and lt > 2.6:
        K.tag(c, W / 2, 1840, "ROYAL MUSEUMS GREENWICH", lt - 2.6, accent=WHITE, size=32)
    if sid == "s2" and lt > 1.0:
        K.pill(c, W / 2, 1560, "SIN SONIDO", 60, bg=0xEE000000, fg=RED, scale=K.ease_back(K.prog(lt, 1.0, 1.3)))
    if sid == "s4":
        k = K.ease_out(K.prog(lt, 1.2, d * .8))
        T = T_NOW + (T_NOGHG - T_NOW) * k
        K.pill(c, W / 2, 1560, f"MEDIA: {round(T)} °C".replace("-", "−"), 58, bg=0xEE000000, fg=CYAN if k > .99 else WHITE)
        if lt > 2.0:
            K.tag(c, W / 2, 1840, "ENERGY EDUCATION · UNIV. DE CALGARY", lt - 2.0, accent=WHITE, size=30)


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        sys.path.insert(0, '/home/claude/tts2'); import check_voice; print(check_voice.check(V['segs'], speed=V["voices"]["nar"][1], voice=V["voices"]["nar"][0]))
    elif sys.argv[1:] == ["dur"]:
        print(round(K.plan(V)["total"], 1), {k: round(v[0], 1) for k, v in K.plan(V)["tl"].items()}); K.hook_lint(V)
    elif len(sys.argv) > 2:
        v3d_run.run3d(V, "aire.js", stills=sys.argv[2].split(","))
    else:
        v3d_run.run3d(V, "aire.js", overlay=overlay, keep=True)
