# 10/12 11:30: IGEV01 09/12 = 406 (+7 desde 399, el último N publicado). Día 11 del RETO 10.000.
# PROMESA CUMPLIDA: 'mañana encendemos la ventana 400 juntos' → la 400 se encendió. Fuegos sobre la ventana 400 (HITO).
# Faltan 9.594 y quedan 22 días (10/12 → 01/01). Ritmo necesario: 436/día.
# Mini-meta visible nueva (regla 09/12): '+10' mañana (superar los +7 de ayer) → drones '406' → '416?'.
CLOCK = dict(falta="9.594", secs=None, label="22 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
HITO = 400
SIGN = dict(lines=["400", "¡SÍ!"], seg="s1", col="#4ade80", qy=3.1)
DRONES = dict(seg="s3", lines=["406", "416?"], at=[0, 20, 4], w=16)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=81, old=74, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="22")
ADVENT = dict(seg="s2", day=10, last=31, txt="400", col=0xFF4ADE80, y=860)
FRESH = [dict(idx=399, color="#4ade80", nota="ventana 400 (hito), +7, casilla 10, 10/12")]
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "MAÑANA: +10"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas otra vez? Lo conseguimos: la ventana cuatrocientos ya está encendida.", cap="¡La *400* ya brilla!", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Ayer se encendieron siete más, y ya somos cuatrocientos seis. Gracias a los que lo mandasteis.", cap="*+7* | ya somos *406*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="Abrimos la casilla diez, y quedan veintidós días para Nochevieja.", cap="Casilla *10* | quedan *22 DÍAS*", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Ayer fueron siete. ¿Mañana podemos llegar a diez? Los drones ya tienen el número.", cap="¿Mañana *+10*?", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="Mándaselo a un amigo, y mañana te enseño si llegamos a cuatrocientos dieciséis.", cap="Mándaselo a *1 AMIGO* | mañana, ¿*416*?"),
]
