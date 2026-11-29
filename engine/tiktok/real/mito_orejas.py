"""3703 MITO 3D (orejas.js): '¿Tus orejas dejan de crecer cuando eres adulto?' → NO (según el estudio).
Fuente: James A. Heathcote, médico de familia, 'Why do old men have big ears?', BMJ 1995; 311: 1668 (23/12/1995): 'In all, 206 patients were studied',
'as we get older our ears get bigger (on average by 0.22 mm a year)'. Matiz: es un estudio TRANSVERSAL (personas distintas de distintas edades), por
eso el guion dice 'cuanto más mayor era la persona, más grande era su oreja' y 'suelen ser más grandes', no que se midiera a la misma persona 50 años.
Cálculo propio: 0,22 mm × 50 años = 11 mm (> 1 cm)."""
import sys
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, v3d_run
from core import W, H, WHITE
GOLD = 0xFFFFC23A; RED = 0xFFFF6A4A; GREEN = 0xFF4ADE80; CYAN = 0xFF8FD0FF
RATE, YEARS = 0.22, 50
assert abs(RATE * YEARS - 11.0) < 1e-9 and RATE * YEARS > 10
V = dict(slug="3703_mito_orejas_crecen", accent=GOLD, drone=0.02, mood="luz", send="ENVÍASELO A ALGUIEN CON OREJAS GRANDES",
         dare=("s1", "MÁNDASELO A TU ABUELO", 1840), vote=("s3", ("SÍ", "NO"), 1, 1580),
         rehook=("s2", "ESPERA… MIRA LAS DE LOS MAYORES"), reveal=("s3", "LA RESPUESTA"),
         segs=[
    dict(id="h", who="nar", say="¿Tus orejas dejan de crecer cuando eres adulto? Mira las de la abuela y las del nieto.",
         cap="¿Tus orejas *DEJAN DE CRECER*?", hold=0.25),
    dict(id="s1", who="nar", cut=True, say="En mil novecientos noventa y cinco, el médico inglés James Heathcote midió las orejas de doscientos seis pacientes.",
         cap="James Heathcote, *1995*: | *206* pacientes", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Y vio que, cuanto más mayor era la persona, más grande era su oreja.",
         cap="Más años, | *OREJA MÁS GRANDE*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="De media, unos cero coma veintidós milímetros más por cada año, así que en cincuenta años es más de un centímetro.",
         cap="*+0,22 mm* al año: | *+1 cm* en 50 años", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Por eso las orejas de los abuelos suelen ser más grandes que las de sus nietos.",
         cap="Los abuelos: | *OREJAS MÁS GRANDES*", hold=0.25),
    dict(id="cta", who="nar", cut=True, say="Comenta cuánto te mide la oreja, y envíaselo a alguien con orejas grandes.",
         cap="¿Cuánto mide la tuya? | *COMENTA*"),
])


def overlay(c, t, P):
    sg = K.seg_at(P, t); sid = sg["id"]; lt = t - sg["a"]; d = sg["b"] - sg["a"]
    if sid == "s1" and lt > 2.4:
        K.pill(c, W / 2, 1480, "206 PACIENTES", 56, bg=0xEE000000, fg=GOLD, scale=K.ease_back(K.prog(lt, 2.4, 2.7)))
        K.tag(c, W / 2, 1840, "J. HEATHCOTE · BMJ · 1995", lt - 2.4, accent=WHITE, size=32)
    if sid == "s2" and lt > .8:
        K.pill(c, W / 2, 1480, "20 → 80 AÑOS", 52, bg=0xEE000000, fg=CYAN, scale=K.ease_back(K.prog(lt, .8, 1.1)))
    if sid == "s3":
        k = K.ease_out(K.prog(lt, .6, d * .8))
        yrs = int(round(YEARS * k)); mm = RATE * yrs
        K.pill(c, W / 2, 1440, f"{yrs} AÑOS · +{mm:.1f} mm".replace(".", ","), 54, bg=0xEE000000, fg=GREEN if yrs == YEARS else WHITE)
    if sid == "s4" and lt > 2.6:
        K.tag(c, W / 2, 1840, "BMJ 1995; 311: 1668", lt - 2.6, accent=WHITE, size=32)


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        sys.path.insert(0, '/home/claude/tts2'); import check_voice; print(check_voice.check(V['segs']))
    elif sys.argv[1:] == ["dur"]:
        print(round(K.plan(V)["total"], 1), {k: round(v[0], 1) for k, v in K.plan(V)["tl"].items()})
    elif len(sys.argv) > 2:
        v3d_run.run3d(V, "orejas.js", stills=sys.argv[2].split(","))
    else:
        v3d_run.run3d(V, "orejas.js", overlay=overlay, keep=True)
