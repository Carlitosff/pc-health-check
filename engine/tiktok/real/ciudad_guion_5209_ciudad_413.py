# 14/12 11:30: IGEV01 13/12 = 413 (+3 desde 410, el último N publicado). Día 15 del RETO 10.000.
# El deseo de ayer ('llegar a 415', faltaban 5) NO se cumplió del todo: 413, a 2. Se dice tal cual y se pide ayuda para los 2 que faltan.
# Faltan 9.587 y quedan 18 días (14/12 → 01/01). Ritmo necesario: 533/día.
# Novedad visible: vuelve la NEVADA con suelo blanco (primera vez en diciembre) + última noche de Gemínidas (meteoros más suaves).
CLOCK = dict(falta="9.587", secs=None, label="18 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
METEORS = dict(seg="h", until="s2", n=25, size=2.6, gap=0.5)
SNOW = dict(seg="s2", ground=True)
SIGN = dict(lines=["413", "+3"], seg="s1", col="#f472b6", qy=3.1)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=88, old=85, shot=[0.4, 3.4, 15.5, 3.1])
DRONES = dict(seg="s3", lines=["413", "415?"], at=[0, 20, 4], w=16)
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="18")
ADVENT = dict(seg="s2", day=14, last=31, txt="413", col=0xFFF472B6, y=860)
FRESH = [dict(idx=412, color="#f472b6", nota="ventana 413, +3, deseo 415 a 2, casilla 14, 14/12 (vuelve la nevada)")]
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "FALTAN 2"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas con los dos que faltan? Porque el deseo de anoche, se quedó a medias.", cap="El deseo se quedó *A MEDIAS*", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Pedí llegar a cuatrocientos quince, y nos quedamos en cuatrocientos trece. Tres ventanas nuevas.", cap="Somos *413*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="Y esta mañana, a la ciudad le ha caído su primera nevada de diciembre.", cap="Primera *NEVADA*", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Solo faltan dos para cumplir el deseo. Con dos personas nuevas, lo tenemos.", cap="Faltan *2* para el *415*", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="Mándaselo a un amigo, y mañana te enseño si lo conseguimos. Quedan dieciocho días para Nochevieja.", cap="Mándaselo a *1 AMIGO* | quedan *18 DÍAS*"),
]
