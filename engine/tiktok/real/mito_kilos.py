"""4003 MITO 3D (kilos.js): '¿En Navidad engordas 5 kilos?' → NO. EXPLOTAR (mito con voto en 3D, crianza/Navidad: azúcar 01/12 = 2,52 envíos/1.000,
3 guardados, 17,4 s y 77,7 % de view rate, el mejor del día). Voz: supertonic:4 (control del A/B; el azúcar fue con la voz nueva).
Fuentes: Yanovski JA y col., 'A prospective study of holiday weight gain', N Engl J Med 2000;342:861-7 (PubMed 10727591) y nota del NICHD
(NIH, 22/03/2000, 'Holiday Weight Gain Slight, But May Last a Lifetime'): 'measured weight ... from 195 volunteers'; pesados cada 6 semanas antes,
durante y después de las fiestas; 'the popular belief that most people gain from five to ten pounds between Thanksgiving and New Year's Day';
'Most of that weight gain (0.8 lb) occurred during the six-week interval between Thanksgiving and New Year's Day' (0,8 lb = 0,36 kg);
'Fewer than 10 percent of subjects gained more than 5 pounds' (5 lb = 2,27 kg); 'weight gained over the winter holidays isn't lost during the rest
of the year'. Estudio en EE. UU. (Acción de Gracias → Año Nuevo): se dice 'en Estados Unidos'."""
import sys
sys.path.insert(0, "/home/claude/tiktok/real")
import skia
import core as K, v3d_run
from core import W, H, WHITE
GOLD = 0xFFFFC23A; RED = 0xFFFF6A4A; GREEN = 0xFF4ADE80; CYAN = 0xFF8FD0FF
assert abs(0.8 * 0.4536 - 0.363) < .001 and 5 * 0.4536 > 2.2
V = dict(slug="4003_mito_kilos_navidad", accent=GOLD, drone=0.02, mood="luz",
         send="A QUIEN YA CUENTA LOS KILOS", dare=("s1", "MÁNDASELO A TU MADRE", 1840),
         vote=("s2", ("SÍ", "NO"), 1, 1580), rehook=("s4", "ESPERA… LA TRAMPA"), reveal=("s2", "LA RESPUESTA"),
         sfx=[("s2", "e0.3", "bell", .18)],
         segs=[
    dict(id="h", who="nar", say="¿En Navidad engordas cinco kilos? Eso dice todo el mundo.",
         cap="¿En Navidad | *+5 KILOS*?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="En Estados Unidos pesaron a ciento noventa y cinco personas antes, durante y después de las fiestas.",
         cap="*195* personas | en la báscula", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="La media no llegó ni a medio kilo. Unos trescientos sesenta gramos.",
         cap="Ni *MEDIO KILO*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="Y menos de una de cada diez personas ganó más de dos kilos.",
         cap="Más de 2 kilos: | menos de *1 de cada 10*", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Pero hay trampa: ese medio kilo ya no se pierde en el resto del año, y se va sumando.",
         cap="No se *PIERDE*… | y se *SUMA*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien ya está contando los kilos de Navidad, y comenta cuántos creías tú.",
         cap="¿Cuántos creías? | *COMENTA*"),
])


def overlay(c, t, P):
    sg = K.seg_at(P, t); sid = sg["id"]; lt = t - sg["a"]; d = sg["b"] - sg["a"]
    if sid == "h":
        K.pill(c, W / 2, 1450, "+5 KG ?", 96, bg=0xEE000000, fg=RED, scale=1.0 + .06 * abs(__import__('math').sin(t * 6)))
    if sid == "s1" and lt > 1.2:
        K.pill(c, W / 2, 1450, "195 PERSONAS", 56, bg=0xEE000000, fg=GOLD, scale=K.ease_back(K.prog(lt, 1.2, 1.5)))
        if lt > 2.2:
            K.tag(c, W / 2, 1840, "YANOVSKI Y COL. · NEJM · 2000", lt - 2.2, accent=WHITE, size=32)
    if sid == "s2":
        k = K.ease_out(K.prog(lt, .3, 1.6))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(150, 900, W - 300, 590), 30, 30), K.fill(0xDD0B0E18))
        for i, (lab, val, col, kg) in enumerate((("LO QUE CREEN", "2–5 KG", RED, 3.5), ("LA MEDIA", "0,36 KG", GREEN, .36))):
            x = W / 2 - 190 + i * 380; h = 360 * kg / 3.5 * k + 8
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 95, 1380 - h, 190, h), 18, 18), K.fill(col))
            K.draw_text(c, val, x, 1380 - h - 30, 50, col)
            K.draw_text(c, lab, x, 1440, 36, WHITE)
    if sid == "s3" and lt > .8:
        K.pill(c, W / 2, 1450, "+2 KG: MENOS DE 1 DE CADA 10", 46, bg=0xEE000000, fg=GOLD, scale=K.ease_back(K.prog(lt, .8, 1.1)))
        if lt > 1.8:
            K.tag(c, W / 2, 1840, "NIH · 22/03/2000", lt - 1.8, accent=WHITE, size=32)
    if sid == "s4" and lt > d * .45:
        K.pill(c, W / 2, 1450, "ENERO… JUNIO… SIGUE AHÍ", 48, bg=0xEE000000, fg=RED, scale=K.ease_back(K.prog(lt, d * .45, d * .45 + .3)))


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        sys.path.insert(0, '/home/claude/tts2'); import check_voice; print(check_voice.check(V['segs']))
    elif sys.argv[1:] == ["dur"]:
        print(round(K.plan(V)["total"], 1), {k: round(v[0], 1) for k, v in K.plan(V)["tl"].items()}); K.hook_lint(V)
    elif len(sys.argv) > 2:
        v3d_run.run3d(V, "kilos.js", stills=sys.argv[2].split(","))
    else:
        v3d_run.run3d(V, "kilos.js", overlay=overlay, keep=True)
