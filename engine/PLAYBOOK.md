# Construimos una ciudad — producción diaria automática (v5 · desde 23/12/2026)

> Manda el prompt de la tarea programada (versión del 22/12/2026). Este PLAYBOOK lo resume y guarda lo técnico. El histórico completo (v4, 25/10–22/12) está en `archivo/PLAYBOOK_v4_hasta_20261222.md`: consúltalo solo para detalles de una pieza del motor.

## 1. Cuenta, concepto y meta
- **Cuenta:** @construimosunaciudad (hasta el 22/12/2026 se llamaba @videosparadormir2018; es la misma). Solo Instagram. Faceless, en español. En Metricool la marca sigue llamándose "Videosparadormir" (blogId **7644457**, nunca 7439936); Europe/Madrid.
- **Concepto:** entre todos construimos una ciudad; cada seguidor enciende una ventana. Dos piezas: la **CIUDAD** (eje, convierte) y la **APUESTA VIRAL** (trae gente nueva).
- **Meta en curso:** 10.000 seguidores antes del **15/01/2027** (punto de partida 441 el 22/12). Después 100.000 antes del 15/02 y luego 1.000.000. En los vídeos se habla SOLO de la meta en curso. Sin premios ni sorteos.
- **Métricas que mandan (en orden):** seguidores ganados por 1.000 vistas de la cuenta (objetivo pasar de ~1 a 3) · envíos por 1.000 de alcance · tiempo medio. Las vistas solas no valen. No juzgues un reel antes de 24 h.

## 2. Rutina diaria (3 reels desde el 23/12: ciudad + 2 apuestas distintas)
> Carlos (23/12): 3 al día para tener dos intentos diarios de viral; no subir a 4 ni bajar a 2 sin que lo diga. Los lunes, comparar vistas por reel y seguidores/1.000 con la semana de 2 al día (16–22/12). La tarea corre con claude-opus-5-6 desde el 24/12.
1. **Preparación:** `git clone --depth 1 -b media-tmp https://github.com/Carlitosff/pc-health-check /home/claude/vpd` y `bash /home/claude/vpd/engine/setup.sh` (recrea /home/claude/tiktok, tts, tts2). Si el repo no está: `add_repo` (Carlitosff/pc-health-check, push). Marca de agua: `HANDLE` en `tiktok/curio.py` y `tiktok/real/core.py` = "@construimosunaciudad" (comprobado 23/12).
2. **Datos propios:** reels de 7 días (IGRE02 fecha, IGRE03 texto, IGRE23 vistas, IGRE11 alcance, IGRE10 likes, IGRE07 com, IGRE21 envíos, IGRE12 guardados, IGRE24 tiempo medio, IGRE28 view rate, IGRE30 skip; en ese orden salen las columnas) y seguidores IGEV01/IGEV43.
3. **Radar de virales (antes de elegir tema, máx. 20 llamadas web):** competencia Metricool IGCR01/03/04/06/07/08 (vacío mientras Carlos no añada cuentas) + web en modo extended. Guarda 3–5 referencias nuevas al día en `virales.md` (enlace, fecha, cifra y su fuente, gancho, estructura, por qué se envía, ¿se puede sin cámara/persona/audio con licencia?). Nunca inventes cifras ni enlaces. Fuentes que cargan: chatfuel.com/blog/instagram-reels-trends (semanal, con enlaces y cifras), scrollsonar (solo deportes), napoleoncat (mensual). NO cargan: tiktok.com, youtube.com/shorts (solo carcasa), timeanddate, meteogram, eltiempo.es, instastatistics.
4. **Apuestas (13:00 y 17:30):** una adapta una referencia del radar y la otra es un hermano de un éxito propio (mecánicas distintas); a las 17:30 la que más puntúe. 5 ideas puntuadas 1–5 en (a) a qué persona concreta y por qué hoy, (b) el resultado sirve para esa persona, (c) se entiende sin sonido en 1 s, (d) prueba de que la mecánica ya funcionó. Se hacen las dos mejores. Hermano = cambiar UNA cosa de un éxito propio. Si una no llega al listón, se publica solo la otra. Si un formato pasa de 3.000 vistas o 8 envíos/1k → hermano en 48 h; dos hermanos seguidos por debajo de la mitad del original → formato muerto.
5. **Ciudad (10:00):** ver §3.
6. **Ambos:** 12–18 s (hasta 25 s si el truco necesita pasos). Resultado o promesa visible en el fotograma 0, sin introducción, movimiento constante, un solo CTA concreto (enviar a alguien o seguir), datos verificados. Revisa preview y varios fotogramas del mp4 final (incluida la marca de agua). Si la apuesta no llega al listón, rehazla; si sigue sin llegar, no se publica y se dice.
7. **Publicación, aprendizaje y resumen:** §4 y §5.

## 3. La CIUDAD
- `python3 /home/claude/tiktok/real/ciudad3d.py <antes> <ahora> <slug> --goal=10000` con guion en `real/ciudad_guion_<slug>.py` (SEGS, FRESH y piezas). Seguidores REALES (IGEV01, último valor; nunca inventar). Antes = último N en `used_topics.md` (sección CIUDAD). Estado en `real/ciudad_state.json`. Render ~10 min. Stills: `--prev t1,t2,...` (solo 3D, sin rótulos).
- **El gancho SIEMPRE pide algo pendiente** con una meta pequeña y visible sin cumplir (asientos del tren, un puente a medias, un estadio sin gradas). Nunca abre celebrando: si se cumplió la de ayer, abre con la nueva y agradece después en una frase. (Datos: pedir llenar el tren 1.730 vistas; tren lleno 172; 4 ciudades-celebración hundidas.)
- **Que se vea CONSTRUIR:** cada edición añade algo concreto y distinto (puerto, estadio, noria, metro, barrio nuevo…).
- Al nuevo se le explica en una frase: cada seguidor enciende una ventana. CTA: seguir para poner la suya. Cuenta atrás al 15/01 (`CLOCK=dict(falta='9.552', secs=None, label='23 DÍAS')`).
- **Vecinos con nombre: DESACTIVADO** hasta que Carlos pase nombres (lista vacía). No prometer trozos con nombre ni construir lo que pidan en comentarios; no inventar vecinos.
- **Capacidad:** `CIUDAD_CAP` (env, por defecto 1.000). Desde el 23/12 la geometría admite ~21.000 ventanas (14 anillos, textura por color); faltan los planos para >1.000. Pendiente: ampliarla a ≥10.000 (instancias, barrios lejanos simplificados) y dejar pensado el salto a 100.000; probar con cifras simuladas SOLO en pruebas.
- Piezas disponibles en el guion (ver `real/v3d/ciudad.js` y el histórico): `BRIDGE` (v65: puente a medias, `n` piezas que faltan, `have` puestas, `tu` segmento en que cae la pieza TÚ, `shots` por segmento), `TRAIN` (asientos '?' = los que faltan; `full=True`), `DRONES` (2 líneas de ≤4 caracteres), `SIGN` (neón, línea 1 ≤4 caracteres), `SUPERMOON`, `SNOW`, `SNOWMAN` (cartel), `TREE` (bolas), `NORIA`, `RINK`, `SLEIGH`, `METEORS`, `TOWER` (bola de Nochevieja: ya no se usa), `ADVENT` (ya no se usa), `DREAM` (apagón), `SPOT`, `HITO`.

## 4. Publicación (Metricool)
- `getBrandSettings`: instagramData conectado. Revisa que los reels del día anterior están PUBLISHED (`getScheduledPosts`; un ERROR 'timeout' se reprograma con el mismo `media`). Si hay error de conexión, avisa a Carlos de que reconecte Instagram.
- Ciudad **10:00**, apuestas **13:00** y **17:30**. `getBestTimeToPostByNetwork` los lunes; cambia la hora solo si los datos lo justifican.
- `createScheduledPost`: providers `[{"network":"instagram"}]`; `instagramData` {type:"REEL", showReelOnFeed:true, isAiGenerated:true}; `videoCoverMilliseconds` 900; `firstCommentText` con la pregunta del CTA; texto con gancho + emoji + 3–5 hashtags. **Sin Trial Reel** (error de requisito de seguidores, 02/11) ni **audio en tendencia** (403, 01/11).
- Subida: mp4 a la raíz de la rama media-tmp, push normal (nunca --force ni borrar ramas). URL `https://raw.githubusercontent.com/Carlitosff/pc-health-check/media-tmp/<archivo>.mp4`. La respuesta debe traer `media` en static.metricool.com. Verifica que hay exactamente 3 reels del día (2 si una apuesta no pasó el listón) sin duplicados y después `git rm` de los mp4 de la raíz (engine/ y stock/ se quedan).

## 5. Aprendizaje y resumen
- Actualiza `used_topics.md`, `learnings.md` y `virales.md`: seguidores, ganados, ritmo necesario, seguidores/1.000 vistas, y por vídeo su referencia, envíos/1k, tiempo medio y skip. Con una sola muestra es "pista", no "regla". Compara la conversión antes y después del cambio de nombre (22/12).
- Resumen a Carlos (SendUserMessage, breve): seguidores · ganados ayer · faltan · días · ritmo necesario; seguidores/1.000 vistas (7 días); los 2 vídeos con hora y su referencia; mejor vídeo reciente y por qué; fallos. Lunes: formatos que siguen/mueren y si el ritmo hace realista la meta (sin maquillar); recordar competidores si siguen vacíos. 15/01: balance y recomendación (seguir, cambiar o cerrar).

## 6. Qué funciona y qué está prohibido (a 24/12)
- **Muertos (dos hermanos fallidos):** cita/luna 'con quien tienes lejos'; el tren de la ciudad.
- **Calculadora:** viva solo si el resultado es de OTRA persona (cumpleaños 7,6 y aniversario 9,2 envíos/1k); la edad propia dio 0,5.
- **Funciona:** lo que sirve PARA OTRA PERSONA concreta con un encargo exacto (calculadora del cumpleaños 5.118 vistas/27 envíos; cita de Nochebuena 3.380/28; superluna 39 envíos; aniversario 10 envíos; te adivino un animal 14). La ciudad cuando PIDE algo pendiente.
- **Da vistas pero no envíos:** adivinar algo tuyo (edad, número 1–31), pruebas en directo (villancico, refranes, sonidos retro).
- **Prohibido salvo referencia con cifras que lo justifique:** rankings de animales, tests de memoria, lotería, "mándalo al grupo", trucos con la misma respuesta para todos, trabalenguas, relleno navideño.
- **Voz:** `supertonicR:5` (`core.VOICES`, ganó el A/B del 04/12). `check_voice.check(segs, speed, voice)` antes del render; avisa si `voice.FALLBACK_USED` no está vacío. Una vez por semana: ¿huggingface.co accesible? (403 hasta el 22/12). Solo si lo es, probar Chatterbox/F5-TTS/XTTS y mandar comparación con SendUserFile. Higgsfield y voces de pago prohibidas sin autorización expresa.

## 7. Motor: lo imprescindible
- Vídeo 2D: `real/dia_YYYYMMDD.py` con `VIDEOS`, `python3 dia_X.py dur` (duraciones + `hook_lint`), `python3 dia_X.py <id> t1,t2,..` (preview en `/home/claude/tiktok/prev/`), `python3 dia_X.py check` (Whisper), `python3 dia_X.py <id>` (render a `/home/claude/tiktok/outdaily/`, ~3–4 min). `qa.py outdaily/*.mp4` antes de subir.
- Claves de V: `send` (pill de enviar, ≤30 car.), `rehook`, `reveal`, `vote`, `sfx`, `dare`, `steady`/`clean` (ilusiones), `music`, `mood`, `hush`, `grade` (3D).
- Zonas: subtítulos y<700; CTA 1120–1540; pill ~1580; tag ~1840. Gancho en un solo bloque (sin `|` antes de 0,9 s: la portada sale a medias). Rótulo del gancho ≤7 palabras.
- Whisper: cifras + palabra que empieza por vocal se funden ('nueve asientos' → 'novecientos'); frases muy cortas en cadena se entienden peor.
- Emojis: sin banderas ni secuencias ZWJ ni U+FE0F; la fuente no trae ♪ ♠ ♣ ♦.
- Procesos: lanza renders con `setsid nohup … < /dev/null &`; no más de 2 Chromium a la vez ni Whisper con dos renders 3D; para matar, PID a mano (un grep con el nombre en el mismo comando mata el shell). mp4 >45 MB se recomprimen solos.
- Datos: cada dato con fuente fiable; cálculos con assert. Para el cielo: PyEphem (`pip install --break-system-packages ephem`) contrastado con una fuente (tutiempo.net cargó el 23/12).
