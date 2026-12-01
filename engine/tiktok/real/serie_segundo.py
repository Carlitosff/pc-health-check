"""3904 SERIE 3D (segundo.js): ¿Y si la Tierra dejara de girar UN SEGUNDO? Parte 28 de ¿QUÉ PASARÍA SI…? (prometida en la 27). EXPLOTAR (la serie
es, con el mito del cuerpo, el formato con más envíos/1.000 de los últimos 7 días: P24 3,4/1.000, P25 1,7/1.000). Voz: supertonic:4 (control del A/B).
Para no repetir la Parte 1 (04/11: frena, sales volando, océanos a los polos, día de 6 meses) esta parte va de lo que pasa EN ESE SEGUNDO: el tirón
en g, el viento frente al récord de tornado y los polos.
Fuentes: Space.com (Rebecca Sohn, 15/01/2024): 'around 1,000 mph (1,600 km/h) at its fastest, which is along the equator'; el físico Andrew Layden
(Bowling Green State University): 'the water, the air, all the buildings ... would cause them to keep going'; los polos serían lo menos afectado.
PBS NOVA 'All About G Forces': 'Fighter pilots can handle ... up to 8 or 9 G's ... by wearing anti-G suits'; John Stapp 'experienced a
record-breaking 46.2 G's' (trineo cohete, 10/12/1954). Wikipedia '1999 Bridge Creek–Moore tornado': '321 mph (517 km/h), the highest wind speed ever
recorded within a tornado' (reanálisis 2021). Cálculo propio: 1.600 km/h = 444 m/s; frenar en 1 s = 444 m/s² = 45 g; 1.600 / 517 = 3,1."""
import sys
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, v3d_run
from core import W, H, WHITE
GOLD = 0xFFFFC23A; CYAN = 0xFF8FD0FF; RED = 0xFFFF6A4A; GREEN = 0xFF4ADE80
V_KMH, G0, TORN = 1600, 9.81, 517
GS = V_KMH / 3.6 / 1.0 / G0
assert 44.5 < GS < 46 and 3 < V_KMH / TORN < 3.2
V = dict(slug="3904_tierra_para_un_segundo", accent=GOLD, drone=0.03, mood="epico", badge="¿QUÉ PASARÍA SI…? · PARTE 28",
         send="MÁNDASELO A QUIEN SE MAREA EN EL COCHE", dare=("s1", "PREGÚNTALE SI AGUANTARÍA", 1840),
         rehook=("s3", "ESPERA… MIRA EL VIENTO"),
         segs=[
    dict(id="h", who="nar", say="¿Y si la Tierra se parara solo un segundo? Mira lo que pasa.",
         cap="¿La Tierra se para *1 SEGUNDO*?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="En el ecuador, el suelo gira a unos mil seiscientos kilómetros por hora, y tú vas con él.",
         cap="Vas a *1.600 km/h*", hold=0.3),
    dict(id="s2", who="nar", cut=True, say="Si frena en un segundo, tu cuerpo sigue, y el tirón sería de unas cuarenta y cinco veces tu peso.",
         cap="Un tirón de | *45 VECES* tu peso", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="Y el aire seguiría igual de rápido: más de tres veces el tornado más fuerte jamás medido.",
         cap="Viento ×3 | el *PEOR TORNADO*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Solo en los polos, donde casi no se gira, te librarías.",
         cap="Solo se salvan | *LOS POLOS*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Comenta dónde te pillaría, y sígueme: en la parte veintinueve, la Tierra pierde su campo magnético.",
         cap="Parte 29: | *SIN CAMPO MAGNÉTICO*"),
])


def overlay(c, t, P):
    sg = K.seg_at(P, t); sid = sg["id"]; lt = t - sg["a"]; d = sg["b"] - sg["a"]
    if sid == "s1" and lt > 1.4:
        K.pill(c, W / 2, 1560, "ECUADOR: 1.600 km/h", 54, bg=0xEE000000, fg=GOLD, scale=K.ease_back(K.prog(lt, 1.4, 1.7)))
        if lt > 2.4:
            K.tag(c, W / 2, 1840, "SPACE.COM · A. LAYDEN", lt - 2.4, accent=WHITE, size=32)
    if sid == "s2":
        k = K.ease_out(K.prog(lt, 1.0, 3.2))
        g = GS * k
        K.pill(c, W / 2, 1560, f"TIRÓN: {g:.0f} g", 58, bg=0xEE000000, fg=RED if k > .99 else WHITE)
        if lt > d * .62:
            K.pill(c, W / 2, 1440, "PILOTO DE CAZA: 9 g", 46, bg=0xEE000000, fg=CYAN, scale=K.ease_back(K.prog(lt, d * .62, d * .62 + .3)))
            K.tag(c, W / 2, 1840, "PBS NOVA · CÁLCULO PROPIO", lt - d * .62, accent=WHITE, size=30)
    if sid == "s3":
        k = K.ease_out(K.prog(lt, .8, d * .8))
        K.pill(c, W / 2, 1440, f"TORNADO RÉCORD: {TORN} km/h", 44, bg=0xEE000000, fg=CYAN)
        K.pill(c, W / 2, 1560, f"VIENTO: {round(V_KMH * k):,} km/h".replace(",", "."), 54, bg=0xEE000000, fg=RED if k > .99 else WHITE)
        if lt > 2.0:
            K.tag(c, W / 2, 1840, "BRIDGE CREEK–MOORE, 1999", lt - 2.0, accent=WHITE, size=30)


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        sys.path.insert(0, '/home/claude/tts2'); import check_voice; print(check_voice.check(V['segs']))
    elif sys.argv[1:] == ["dur"]:
        print(round(K.plan(V)["total"], 1), {k: round(v[0], 1) for k, v in K.plan(V)["tl"].items()}); K.hook_lint(V)
    elif len(sys.argv) > 2:
        v3d_run.run3d(V, "segundo.js", stills=sys.argv[2].split(","))
    else:
        v3d_run.run3d(V, "segundo.js", overlay=overlay, keep=True)
