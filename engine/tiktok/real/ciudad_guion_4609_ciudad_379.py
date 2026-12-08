# 08/12 11:30: IGEV01 07/12 = 379 (+2 desde 377, el último N publicado). Día 9 del RETO 10.000.
# Faltan 9.621 y quedan 24 días (08/12 → 01/01). Ritmo necesario: 401/día. Día flojo: se dice tal cual, sin dramatizar.
# Gancho con petición en 2ª persona ('¿Me ayudas?': las dos ciudades con más envíos abrían así; la del 07/12 con '¿Ves…?' cayó a 182 de alcance).
# Novedad visible: los drones marcan la PRÓXIMA PARADA '400' (mini-meta a 21 seguidores), ventana 379 ROJA con neón '+2', casilla 8 del adviento, árbol 54 bolas.
CLOCK = dict(falta="9.621", secs=None, label="24 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
SPOT = dict(sweep=True, nodim=True)
SIGN = dict(lines=["+2", "379"], seg="s1", col="#ff5a5f", qy=3.1)
DRONES = dict(seg="s3", lines=["379", "400"], at=[0, 20, 4], w=16)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=54, old=52, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="24")
ADVENT = dict(seg="s2", day=8, last=31, txt="+2", col=0xFFFF5A5F, y=1120)
FRESH = [dict(idx=378, color="#ff5a5f", nota="ventana 379, +2, casilla 8 del calendario de adviento, próxima parada 400, 08/12")]
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "MIRA LOS DRONES"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas? Ayer solo se encendieron dos ventanas en la ciudad.", cap="¿Me *AYUDAS*?", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Pasamos de trescientas setenta y siete a trescientas setenta y nueve. Os lo cuento tal cual.", cap="De *377* | a *379*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="Hoy abrimos la casilla ocho del calendario, y quedan veinticuatro días.", cap="Casilla *8* | quedan *24 DÍAS*", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Los drones marcan la próxima parada: cuatrocientas ventanas.", cap="Próxima parada: *400*", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="Solo faltan veintiuna. Si veintiuno de vosotros traéis a un amigo, mañana llegamos. ¿Me ayudas?", cap="Faltan *21* para *400* | Mándaselo a *1 AMIGO*"),
]
