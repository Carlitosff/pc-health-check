# 02/12 11:30: IGEV01 01/12 = 345 (+5 desde 340, el último N publicado; dato real de Metricool: 30/11 340, 01/12 345). Día 3 del RETO 10.000.
# Faltan 9.655 y quedan 30 días (02/12 → 01/01). Ritmo necesario: 322/día. Prometido ayer: 'si cada uno se lo manda a un amigo, mañana el árbol tiene el doble de bolas'.
# NO se ha doblado (+5, no +15): se dice tal cual. Novedad (v43): el árbol AMANECE con las 15 bolas de ayer encendidas y se le suman las 5 nuevas una a una;
# y un MUÑECO DE NIEVE con la cuenta atrás '30' (días que quedan) en el CTA. Sin premios ni sorteos.
CLOCK = dict(falta="9.655", secs=None, label="30 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SPOT = dict(sweep=True, nodim=True, shot=[6, 10, 24])
SNOW = dict(seg="h", ground=True)
TREE = dict(seg="s3", at=[-3.2, 10.5], s=1, bulbs=20, old=15, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[1.2, 8.6], s=1.15, sign="30")
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "5 BOLAS NUEVAS"))
SEGS = [
 dict(id="h", who="nar", say="Ayer os prometí el doble de bolas en el árbol, y no ha pasado.", cap="Os prometí el *DOBLE*… | y no ha pasado", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Hoy se han encendido cinco ventanas, y ya somos trescientas cuarenta y cinco.", cap="*+5* · ya somos *345*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="El foco busca las cinco nuevas, mientras sigue nevando sobre la ciudad.", cap="Las *5* nuevas, | una a una", hold=.4),
 dict(id="s3", who="nar", cut=True, say="El árbol guarda las quince bolas de ayer, y hoy se le encienden cinco más, una por cada uno de vosotros.", cap="*15* de ayer | + *5* de hoy", hold=1.4),
 dict(id="cta", who="nar", cut=True, say="Faltan nueve mil seiscientas cincuenta y cinco, y quedan treinta días. Mándaselo hoy a un amigo, y mañana lo volvemos a intentar.", cap="Faltan *9.655* · *30 DÍAS* | Mándaselo a *1 AMIGO*"),
]
