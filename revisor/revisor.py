"""Revisor por lotes de la traducción de DoLPlus con Qwen local (Ollama).

Flujo:
  1. importar   : carga v6-translations.json en revisor.db (una vez).
  2. reglas     : correcciones mecánicas sin modelo (comillas, nombres en minúscula).
  3. qwen       : envía lotes de frases a Qwen; solo devuelve las que hay que corregir.
  4. exportar   : genera un v6-translations.json corregido (no toca el original).

Todo se guarda por lote en SQLite, así que se puede cortar (Ctrl+C) y reanudar.
"""
import argparse, collections, difflib, json, random, re, sqlite3, sys, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / 'revisor.db'
CONFIG = ROOT / 'config.json'
GLOSSARY = ROOT / 'glosario.json'

# ---------- base de datos ----------

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.executescript('''
    PRAGMA journal_mode=WAL;
    CREATE TABLE IF NOT EXISTS entries(
        id INTEGER PRIMARY KEY, en TEXT NOT NULL, es_orig TEXT NOT NULL, es TEXT NOT NULL,
        method TEXT, prioridad INTEGER DEFAULT 0,
        estado TEXT DEFAULT 'pendiente',   -- pendiente | revisada | corregida | rechazada
        fuente TEXT,                       -- regla | qwen
        nota TEXT, actualizado REAL);
    CREATE INDEX IF NOT EXISTS ix_estado ON entries(estado, prioridad);
    CREATE TABLE IF NOT EXISTS lotes(id INTEGER PRIMARY KEY, creado REAL, n INTEGER,
        corregidas INTEGER, rechazadas INTEGER, segundos REAL, error TEXT);
    ''')
    return con

# ---------- tokens técnicos que nunca deben cambiar ----------

TECH = re.compile(r'<<.*?>>|\[\[.*?\]\]|<[^<>]+>|\$[A-Za-z_][\w.\[\]"\']*|_[A-Za-z]\w*|\{[^{}]*\}|&\w+;|\d+')

def tech_tokens(s):
    return collections.Counter(TECH.findall(s))

def tokens_ok(en, es):
    """Los tokens técnicos del original deben seguir intactos en la traducción."""
    a, b = tech_tokens(en), tech_tokens(es)
    for k, v in a.items():
        if not k.isdigit() and b.get(k, 0) < v:
            return False
    return all(a.get(k, 0) >= v for k, v in b.items() if not k.isdigit())

PUNT_BORDE = ',.;:'

def edge_ok(en, es):
    """Los átomos son fragmentos: conservar espacios y puntuación de los bordes."""
    if (en[:1].isspace(), en[-1:].isspace()) != (es[:1].isspace(), es[-1:].isspace()):
        return False
    a, b = en.strip(), es.strip()
    if a[:1] in PUNT_BORDE and b[:1] != a[:1]:
        return False
    return True

def parecido(a, b):
    return difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio()

VOS_OK = {"seis", "dieciséis", "veintiséis"}
# Palabras propias de España que no deben entrar en una traducción latinoamericana neutra.
ESPANA = re.compile(r'\b(foll(?!et|aj)\w*|gilipollas|ordenador(es)?|chaval\w*|mola\w*|guay|ch[aá]ndal|zumos?|m[oó]vil(es)?|pollas?|gafas|coches?)\b', re.I)


def aceptable(en, es_ant, nuevo, dirigido=False):
    """Devuelve None si la corrección de Qwen es aceptable, o el motivo del rechazo."""
    if not nuevo.strip():
        return 'vacía'
    if not tokens_ok(en, nuevo):
        return 'tokens técnicos alterados'
    if not edge_ok(en, nuevo):
        return 'bordes del fragmento alterados'
    if nuevo.count('"') != en.count('"') and abs(nuevo.count('"') - en.count('"')) >= abs(es_ant.count('"') - en.count('"')):
        return 'comillas no coinciden con el original'
    if re.search(r'\b(vosotros|vosotras|os|vuestros?|vuestras?|sois)\b', nuevo, re.I) and not re.search(r'\b(vosotros|os)\b', es_ant, re.I):
        return 'usa vosotros (España)'
    if [w for w in re.findall(r'\b\w+(?:áis|éis)\b', nuevo, re.I) if w.lower() not in VOS_OK]:
        return 'usa vosotros (España)'
    if ESPANA.search(nuevo) and not ESPANA.search(es_ant):
        return 'vocabulario de España'
    # Qwen a veces cruza las respuestas entre frases del lote: la corrección debe parecerse a la anterior.
    # (en el reintento dirigido va de una en una y puede traducir desde el inglés: no hay cruce posible)
    if not dirigido and parecido(es_ant, nuevo) < 0.45:
        return 'demasiado distinta (posible cruce de frases)'
    if len(nuevo) > max(len(es_ant), len(en)) * 1.6 + 15:
        return 'añade texto'
    return None

# ---------- importar ----------

def leer_origen(path):
    if str(path).endswith('.jsonl'):
        return [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]
    return json.load(open(path, encoding='utf-8'))

def cmd_importar(a):
    """Añade las entradas que falten; nunca pisa las ya importadas ni sus correcciones."""
    con = connect()
    rows = leer_origen(a.origen)
    antes = con.execute('SELECT COUNT(*) FROM entries').fetchone()[0]
    con.executemany('INSERT OR IGNORE INTO entries(id,en,es_orig,es,method) VALUES(?,?,?,?,?)',
                    [(r['id'], r['text'], r['es'], r['es'], r.get('method')) for r in rows])
    # Prioridad: la traducción automática Opus-MT primero; lo ya revisado al final.
    con.execute("UPDATE entries SET prioridad=1 WHERE method LIKE 'local-opus%'")
    con.commit()
    print('Nuevas importadas', con.execute('SELECT COUNT(*) FROM entries').fetchone()[0] - antes)

# ---------- reglas mecánicas ----------

FIJOS = {'Black Wolf': 'Lobo Negro', 'Great Hawk': 'Gran Halcón', 'Ivory Wraith': 'Espectro de Marfil', 'Night Monster': 'Monstruo de la noche'}

def regla(en, es, nombres):
    nuevo = es
    # Comillas: el juego usa comillas rectas; Opus-MT a veces cierra con ” o “.
    if '"' in en:
        nuevo = nuevo.replace('”', '"').replace('“', '"')
    # Nombres propios que Opus-MT dejó en minúscula ("bailey" -> "Bailey").
    for n in nombres:
        if n in en and re.search(r'\b' + n.lower() + r'\b', nuevo):
            nuevo = re.sub(r'\b' + n.lower() + r'\b', n, nuevo)
    nuevo = mayusculas(en, nuevo)
    # Punto duplicado tras la comilla de cierre: si el inglés termina en ." el español no lleva ".
    if en.rstrip().endswith('."') and nuevo.rstrip().endswith('".'):
        fin = nuevo.rstrip()
        nuevo = fin[:-2] + ('"' if fin[:-2].endswith(('.', '!', '?', '…')) else '."') + nuevo[len(fin):]
    # "says" en presente: Opus-MT suele poner "dijo".
    if re.search(r'\bsays\b', en) and not re.search(r'\bsaid\b', en):
        nuevo = re.sub(r'\bdijo\b', 'dice', nuevo)
    # Nombres fijos de criaturas que no deben traducirse distinto en cada escena.
    for k, v in FIJOS.items():
        if k in en:
            nuevo = re.sub(r'\b' + re.escape(k) + r'\b', v, nuevo)
    # Pronombre tras preposición: "hacia tú" -> "hacia ti", "con ti" -> "contigo" ("entre tú y" es correcto).
    nuevo = re.sub(r'\b([Cc])on (tú|ti)\b', lambda m: m.group(1) + 'ontigo', nuevo)
    nuevo = re.sub(r'\b(a|hacia|de|para|sobre|por|sin|contra|tras|ante|desde|en)\s+tú\b(?!\s+a\s+tú)', r'\1 ti', nuevo, flags=re.I)
    # Fragmentos de código JavaScript que Opus-MT "tradujo": se dejan como el original.
    if CODIGO.search(en):
        nuevo = en
    return nuevo

PARECE_CODIGO = re.compile(r'\]\.|\bis "|widget|\? "|==|\w\.\w+\(')

def mayusculas(en, es):
    """Mayúscula al empezar oración: '. puedes' -> '. Puedes'; al abrir diálogo: 'dice, "hola' -> 'dice, "Hola'.
    No toca: lo que sigue a un diálogo ('"¡Vuelve!" gritas'), puntos suspensivos, palabras citadas
    a mitad de frase ('tus "talones"') ni texto con aspecto de código."""
    if PARECE_CODIGO.search(en):
        return es
    up = lambda m: m.group(1) + m.group(2).upper()
    es = re.sub(r'((?<!\.)[.!?]\s+[¿¡]*)([a-záéíóúñ])', up, es)
    if re.match(r'\s*"[¿¡]*[A-Z]', en):
        es = re.sub(r'^(\s*"[¿¡]*)([a-záéíóúñ])', up, es)
    # comilla de apertura (cantidad par de comillas antes) tras puntuación
    def abre(m):
        return up(m) if es[:m.start()].count('"') % 2 == 0 else m.group(0)
    return re.sub(r'([.,:!?]\s+"[¿¡]*)([a-záéíóúñ])', abre, es)

CODIGO = re.compile(r'\bvar\b|jQuery|Renderer\.|Skin\.color|\bopts\b|^\s*(if|for) \(')

# ---------- detección de errores sistemáticos (para reintento dirigido) ----------

DETECTORES = [
    ('vosotros', 'usa formas de España (vosotros/os/-áis/-éis); en Latinoamérica: "ustedes" o "los dos" con verbo en 3.ª plural (llegan, vuelan), "los/les" en vez de "os"',
     lambda en, es: bool([w for w in re.findall(r'\b\w+(?:áis|éis)\b', es, re.I) if w.lower() not in VOS_OK])
                    or re.search(r'\b(vosotros|vosotras|vuestros?|vuestras?|sois|os)\b', es)),
    ('tues', '"túes"/"tú ha" es un error: "you" plural = "ustedes"; "you two" = "ustedes dos"/"los dos"; "tú has"',
     lambda en, es: re.search(r'\btúes\b|\btú ha\b', es, re.I)),
    ('tu_3a', '"tú" con verbo en 3.ª persona: usa la 2.ª ("tú te sientas", "tú estás", "preguntas")',
     lambda en, es: re.search(r'\b[Tt]ú (se|está|tiene|puede|hace|es|sella|siente)\b|\b(pregunta|dice) tú\b', es)),
    ('desconocido', 'contiene "⁇", un carácter perdido: restáuralo copiándolo del inglés (=, |, <, \\, ñ...)',
     lambda en, es: '⁇' in es),
    ('ingles', 'quedó en inglés: tradúcelo al español',
     lambda en, es: (len(en) > 25 and es.strip() == en.strip() and re.search(r'\b(the|you|your|and)\b', en) and not CODIGO.search(en))
                    or len(re.findall(r'\b(the|you|your|with|and|they|she|he|but)\b', es)) >= 2),
]

def problemas(en, es):
    return [(k, h) for k, h, f in DETECTORES if f(en, es)]

def cmd_detectar(a):
    """Marca para reintento dirigido las entradas con errores sistemáticos (de cualquier prioridad)."""
    con = connect()
    n = collections.Counter()
    for r in con.execute("SELECT id,en,es FROM entries").fetchall():
        p = problemas(r['en'], r['es'])
        if p:
            con.execute("UPDATE entries SET estado='marcada',nota=? WHERE id=?", ('; '.join(h for _, h in p), r['id']))
            n.update(k for k, _ in p)
    con.commit()
    print('Marcadas:', dict(n))

def cmd_reglas_todo(a):
    """Aplica las reglas de pronombres y código a todas las entradas (también las ya revisadas)."""
    con = connect()
    nombres = json.load(open(GLOSSARY, encoding='utf-8'))['nombres_propios']
    n = 0
    for r in con.execute("SELECT id,en,es FROM entries").fetchall():
        nuevo = regla(r['en'], r['es'], nombres)
        if nuevo != r['es'] and (tokens_ok(r['en'], nuevo) or nuevo == r['en']):
            con.execute("UPDATE entries SET es=?,fuente=COALESCE(fuente||'+regla2','regla2'),actualizado=? WHERE id=?", (nuevo, time.time(), r['id']))
            n += 1
    con.commit()
    print('Corregidas por reglas:', n)

def cmd_reglas(a):
    con = connect()
    nombres = json.load(open(GLOSSARY, encoding='utf-8'))['nombres_propios']
    n = 0
    for r in con.execute("SELECT id,en,es FROM entries WHERE prioridad=1 AND fuente IS NULL").fetchall():
        nuevo = regla(r['en'], r['es'], nombres)
        if nuevo != r['es'] and tokens_ok(r['en'], nuevo):
            con.execute("UPDATE entries SET es=?,fuente='regla',actualizado=? WHERE id=?", (nuevo, time.time(), r['id']))
            n += 1
    con.commit()
    print('Corregidas por reglas:', n)

# ---------- Qwen ----------

SISTEMA = '''Eres corrector de la traducción al español latinoamericano neutro del videojuego de texto para adultos Degrees of Lewdity. Todos los personajes son adultos. Traduce fielmente, incluido el contenido sexual o violento, sin suavizarlo.

Recibes una lista JSON de fragmentos {"i", "en", "es"}. "es" es una traducción automática. Muchos fragmentos están cortados a mitad de frase porque el juego inserta nombres o variables entre ellos: es normal, no completes ni unas frases.

Corrige solo errores reales:
- significado equivocado, palabras sin traducir o texto omitido;
- gramática: concordancia, "a" personal ("agarras a Avery"), tiempos verbales;
- el jugador es "tú" (tuteo), nunca "usted"; "you" plural es "ustedes";
- nombres propios de personajes con mayúscula y sin traducir;
- frases poco naturales en español;
- "says" es "dice" (presente), no "dijo".
Usa "ustedes", nunca "vosotros": "you both"/"the two of you" = "ustedes dos"/"los dos" con el verbo en 3.ª persona plural (llegan, vuelan, se abrazan), jamás -áis/-éis ni "os". Tras preposición: "a ti", "hacia ti", "contigo". Respeta los nombres del glosario.
Vocabulario latinoamericano, nunca de España: celular (no móvil), computadora (no ordenador), lentes (no gafas), pantalones deportivos (no chándal), jugo (no zumo), auto (no coche), tomar/agarrar (no coger, que es vulgar en Latinoamérica), verga o pene (no polla), cogerse/tener sexo (no follar), "de acuerdo" (no "vale"), chico/amigo (no tío/chaval).
No cambies lo que ya está bien. Conserva exactamente los espacios al inicio y al final, las etiquetas HTML, las macros <<...>>, las variables $x / _x y la puntuación final. Conserva las comillas rectas ".

Si un fragmento trae "problema", ese error está confirmado: corrígelo obligatoriamente.
Cada corrección corresponde EXACTAMENTE al fragmento con ese mismo "i"; no mezcles fragmentos.
Responde SOLO con JSON: {"correcciones":[{"i":número,"es":"traducción corregida"}]}. Si todo está bien: {"correcciones":[]}.'''

def ollama(cfg, mensajes, schema):
    payload = {'model': cfg['model'], 'messages': mensajes, 'stream': False, 'think': False,
               'format': schema, 'keep_alive': '30m',
               'options': {'temperature': cfg['temperature'], 'num_ctx': cfg['num_ctx'], 'num_predict': cfg['num_predict']}}
    req = urllib.request.Request(cfg['url'] + '/api/chat', json.dumps(payload).encode(), {'Content-Type': 'application/json'})
    for intento in range(30):  # si Ollama se reinicia (actualización, cierre), esperar hasta ~5 min
        try:
            with urllib.request.urlopen(req, timeout=cfg['timeout']) as r:
                return json.loads(r.read())
        except urllib.error.URLError as ex:
            if not isinstance(getattr(ex, 'reason', None), ConnectionError) or intento == 29:
                raise
            time.sleep(10)

def lotes(rows, max_items, max_chars):
    lote, chars = [], 0
    for r in rows:
        size = len(r['en']) + len(r['es'])
        if lote and (len(lote) >= max_items or chars + size > max_chars):
            yield lote; lote, chars = [], 0
        lote.append(r); chars += size
    if lote:
        yield lote

def glosario_para(lote, glos):
    texto = ' '.join(r['en'] for r in lote)
    return {k: v for k, v in glos['terminos'].items() if re.search(r'\b' + re.escape(k) + r'\b', texto)}

def cmd_qwen(a):
    cfg = json.load(open(CONFIG, encoding='utf-8'))
    glos = json.load(open(GLOSSARY, encoding='utf-8'))
    con = connect()
    estado = 'rechazada' if a.rechazadas else 'marcada' if a.marcadas else 'pendiente'
    q = "SELECT id,en,es,nota FROM entries WHERE estado='%s' AND prioridad>=%d" % (estado, 0 if (a.todo or a.marcadas) else 1)
    if a.ids:
        ids = [int(x) for x in Path(a.ids).read_text().split()]
        q += ' AND id IN (%s)' % ','.join(map(str, ids))
    q += ' ORDER BY id'
    if a.limite:
        q += ' LIMIT %d' % a.limite
    rows = [dict(r) for r in con.execute(q)]
    schema = {'type': 'object', 'required': ['correcciones'], 'properties': {'correcciones': {'type': 'array', 'items': {
        'type': 'object', 'required': ['i', 'es'], 'properties': {'i': {'type': 'integer'}, 'es': {'type': 'string'}}}}}}
    total, t0, hechas = len(rows), time.time(), 0
    print(f'Pendientes en esta tanda: {total}')
    # Las rechazadas se reintentan de una en una: así Qwen no puede cruzar frases.
    uno_a_uno = a.rechazadas or a.marcadas
    for lote in lotes(rows, 1 if uno_a_uno else cfg['lote_max'], cfg['lote_chars']):
        datos = [{'i': k, 'en': r['en'], 'es': r['es']} | ({'problema': r['nota']} if a.marcadas else {}) for k, r in enumerate(lote)]
        g = glosario_para(lote, glos)
        user = ('Glosario obligatorio: ' + json.dumps(g, ensure_ascii=False) + '\n' if g else '') + json.dumps(datos, ensure_ascii=False)
        ts = time.time(); corr = rech = 0; err = None
        try:
            resp = ollama(cfg, [{'role': 'system', 'content': SISTEMA}, {'role': 'user', 'content': user}], schema)
            fixes = json.loads(resp['message']['content'])['correcciones']
            por_i = {f['i']: f['es'] for f in fixes if isinstance(f.get('i'), int) and 0 <= f['i'] < len(lote)}
            ahora = time.time()
            for k, r in enumerate(lote):
                nuevo = por_i.get(k)
                if a.marcadas:  # reintento dirigido: debe quitar el problema detectado
                    motivo = None if nuevo else 'sin corrección'
                    motivo = motivo or (problemas(r['en'], nuevo) and 'sigue con el problema') or aceptable(r['en'], r['es'], nuevo, dirigido=True)
                    if motivo is None:
                        con.execute("UPDATE entries SET es=?,estado='corregida',fuente=COALESCE(fuente||'+dirigida','dirigida'),nota=NULL,actualizado=? WHERE id=?", (nuevo, ahora, r['id'])); corr += 1
                    else:
                        con.execute("UPDATE entries SET estado='marcada_fallo',nota=?,actualizado=? WHERE id=?", (r['nota'] + ' || ' + motivo + ' | ' + (nuevo or ''), ahora, r['id'])); rech += 1
                elif nuevo is None or nuevo == r['es']:
                    con.execute("UPDATE entries SET estado='revisada',actualizado=? WHERE id=?", (ahora, r['id']))
                elif (motivo := aceptable(r['en'], r['es'], nuevo)) is None:
                    con.execute("UPDATE entries SET es=?,estado='corregida',fuente=COALESCE(fuente||'+qwen','qwen'),actualizado=? WHERE id=?", (nuevo, ahora, r['id'])); corr += 1
                else:
                    con.execute("UPDATE entries SET estado='rechazada',nota=?,actualizado=? WHERE id=?", (motivo + ' | ' + nuevo, ahora, r['id'])); rech += 1
        except Exception as ex:  # el lote queda pendiente y se reintenta en la próxima ejecución
            err = repr(ex)[:500]
        con.execute('INSERT INTO lotes(creado,n,corregidas,rechazadas,segundos,error) VALUES(?,?,?,?,?,?)',
                    (time.time(), len(lote), corr, rech, time.time() - ts, err))
        con.commit()
        hechas += len(lote)
        vel = hechas / (time.time() - t0)
        print(f'{hechas}/{total}  lote {len(lote)}: {corr} corregidas, {rech} rechazadas, {time.time()-ts:.1f}s'
              f'  | {vel:.2f} frases/s' + (f'  ERROR {err}' if err else ''), flush=True)

# ---------- informes y exportación ----------

def cmd_estado(a):
    con = connect()
    for r in con.execute('SELECT prioridad,estado,COUNT(*) n FROM entries GROUP BY 1,2 ORDER BY 1 DESC,2'):
        print(dict(r))
    print('reglas:', con.execute("SELECT COUNT(*) FROM entries WHERE fuente LIKE 'regla%'").fetchone()[0])
    l = con.execute('SELECT SUM(n),SUM(segundos),SUM(error IS NOT NULL) FROM lotes').fetchone()
    if l[0]:
        print(f'Qwen: {l[0]} frases en {l[1]/60:.1f} min ({l[0]/l[1]:.2f} frases/s), lotes con error: {l[2]}')

def cmd_muestra(a):
    con = connect()
    for r in con.execute("SELECT id,en,es_orig,es,estado,fuente,nota FROM entries WHERE estado IN ('corregida','rechazada') OR fuente IS NOT NULL ORDER BY id LIMIT ?", (a.n,)):
        print(f"[{r['id']}] {r['estado']} {r['fuente'] or ''}\n  EN : {r['en']}\n  MT : {r['es_orig']}\n  NUE: {r['es']}" + (f"\n  RECH: {r['nota']}" if r['nota'] else '') + '\n')

def cmd_exportar(a):
    con = connect()
    nuevos = {r['id']: r['es'] for r in con.execute('SELECT id,es FROM entries WHERE es<>es_orig')}
    rows = leer_origen(a.origen)
    for r in rows:
        if r['id'] in nuevos:
            r['es'] = nuevos[r['id']]
    # integrate-v64.cjs lee v6-translations.jsonl (una entrada por línea).
    if a.destino.endswith('.jsonl'):
        texto = ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows)
    else:
        texto = json.dumps(rows, ensure_ascii=False)
    Path(a.destino).write_text(texto, encoding='utf-8')
    print('Exportado', a.destino, 'con', len(nuevos), 'cambios')

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    x = s.add_parser('importar'); x.add_argument('origen')
    s.add_parser('reglas')
    x = s.add_parser('qwen'); x.add_argument('--limite', type=int); x.add_argument('--ids')
    x.add_argument('--rechazadas', action='store_true', help='reintentar una a una las rechazadas')
    x.add_argument('--marcadas', action='store_true', help='reintento dirigido de las marcadas por "detectar"')
    s.add_parser('detectar'); s.add_parser('reglas_todo')
    x.add_argument('--todo', action='store_true', help='incluir también lo ya revisado antes (no solo Opus-MT)')
    s.add_parser('estado')
    x = s.add_parser('muestra'); x.add_argument('-n', type=int, default=40)
    x = s.add_parser('exportar'); x.add_argument('origen'); x.add_argument('destino')
    a = p.parse_args()
    globals()['cmd_' + a.cmd](a)

if __name__ == '__main__':
    main()
