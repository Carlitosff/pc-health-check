"""3704 SERIE 3D (oceanos.js): ¿Y si la Tierra se quedara sin océanos? Parte 26 de ¿QUÉ PASARÍA SI…? (prometida en la 25).
Fuentes: USGS Water Science School, 'How Much Water is There on Earth?': 'the oceans hold about 96.5 percent of all Earth's water'; océanos, mares y
bahías 1.338.000.000 km³; esfera de toda el agua 'about 860 miles (about 1,385 kilometers) in diameter'. NOAA Ocean Service ('How much oxygen comes
from the ocean?'): 'Scientists estimate that roughly half of the oxygen production on Earth comes from the ocean'.
Cálculo propio: 1.338e9 km³ / 510,07e6 km² (superficie de la Tierra) = 2,62 km de capa; Madrid–Roma en ortodrómica ≈ 1.364 km (≈ 1.385)."""
import sys, math
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, v3d_run
from core import W, H, WHITE
GOLD = 0xFFFFC23A; CYAN = 0xFF8FD0FF; RED = 0xFFFF6A4A; GREEN = 0xFF4ADE80
OCEAN_KM3, AREA_KM2, BALL_KM = 1.338e9, 510.07e6, 1385
LAYER = OCEAN_KM3 / AREA_KM2
assert 2.55 < LAYER < 2.7
ball_from_vol = (6 * 1.386e9 / math.pi) ** (1 / 3)
assert abs(ball_from_vol - BALL_KM) < 5, ball_from_vol
V = dict(slug="3704_tierra_sin_oceanos", accent=GOLD, drone=0.03, mood="epico", badge="¿QUÉ PASARÍA SI…? · PARTE 26",
         send="ENVÍASELO A QUIEN AME LA PLAYA", dare=("s1", "PREGÚNTALE QUÉ ECHARÍA DE MENOS", 1840),
         rehook=("s2", "ESPERA… AHORA JUNTO TODA EL AGUA"),
         sfx=[("h", .6, "bubble", .12), ("h", 1.8, "bubble", .1), ("s1", .5, "bubble", .1)],
         segs=[
    dict(id="h", who="nar", say="¿Y si la Tierra se quedara sin océanos? Mira cómo se vacía el mar.",
         cap="¿Una Tierra *SIN OCÉANOS*?", hold=0.25),
    dict(id="s1", who="nar", cut=True, say="Ahí está casi toda el agua del planeta, el noventa y seis coma cinco por ciento.",
         cap="El *96,5 %* del agua | está en el mar", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Junta toda el agua de la Tierra en una bola, y mediría unos mil trescientos ochenta y cinco kilómetros, como de Madrid a Roma.",
         cap="Una bola de *1.385 km*", hold=0.25),
    dict(id="s3", who="nar", cut=True, say="Repartida por todo el planeta, sería una capa de solo dos kilómetros y medio.",
         cap="Una capa de *2,6 km*", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Y sin el mar perderíamos la fábrica de cerca de la mitad del oxígeno que se produce en la Tierra.",
         cap="Se iría | *LA MITAD DEL OXÍGENO*", hold=0.25),
    dict(id="cta", who="nar", cut=True, say="Comenta qué echarías de menos, y sígueme, porque en la parte veintisiete, la Tierra se queda sin atmósfera.",
         cap="¿Qué echarías de menos? | *COMENTA*"),
])


def overlay(c, t, P):
    sg = K.seg_at(P, t); sid = sg["id"]; lt = t - sg["a"]; d = sg["b"] - sg["a"]
    if sid == "s1" and lt > 1.4:
        K.pill(c, W / 2, 1560, "96,5 % DEL AGUA", 58, bg=0xEE000000, fg=CYAN, scale=K.ease_back(K.prog(lt, 1.4, 1.7)))
        if lt > 3.0:
            K.tag(c, W / 2, 1840, "USGS · SERVICIO GEOLÓGICO DE EE. UU.", lt - 3.0, accent=WHITE, size=30)
    if sid == "s2" and lt > 2.2:
        K.pill(c, W / 2, 1560, "≈ MADRID → ROMA", 54, bg=0xEE000000, fg=GOLD, scale=K.ease_back(K.prog(lt, 2.2, 2.5)))
    if sid == "s3":
        k = K.ease_out(K.prog(lt, 1.0, d * .75))
        K.pill(c, W / 2, 1560, f"CAPA: {LAYER * k:.1f} km".replace(".", ","), 56, bg=0xEE000000, fg=GREEN if k > .99 else WHITE)
    if sid == "s4" and lt > 2.4:
        K.pill(c, W / 2, 1560, "≈ 50 % DEL OXÍGENO", 56, bg=0xEE000000, fg=GREEN, scale=K.ease_back(K.prog(lt, 2.4, 2.7)))
        K.tag(c, W / 2, 1840, "NOAA OCEAN SERVICE", lt - 2.4, accent=WHITE, size=32)


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        sys.path.insert(0, '/home/claude/tts2'); import check_voice; print(check_voice.check(V['segs']))
    elif sys.argv[1:] == ["dur"]:
        print(round(K.plan(V)["total"], 1), {k: round(v[0], 1) for k, v in K.plan(V)["tl"].items()})
    elif len(sys.argv) > 2:
        v3d_run.run3d(V, "oceanos.js", stills=sys.argv[2].split(","))
    else:
        v3d_run.run3d(V, "oceanos.js", overlay=overlay, keep=True)
