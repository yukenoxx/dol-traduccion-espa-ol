"""Traduce con Qwen (Ollama, GPU local) una lista de textos en inglés, por lotes y retomable.
Uso: python qwen_lotes.py entrada.json salida.json [--max 15] [--chars 1800]
entrada.json: lista de textos (o lista de [texto, contexto]).  salida.json: {texto: traducción} (se guarda cada lote).
Si se corta (apagado, cierre), al volver a lanzarlo sigue donde quedó."""
import json, sys, time, re, argparse, urllib.request
from pathlib import Path
sys.path.insert(0, r'D:\traduccion degress of lewdity\revisor')
import revisor as R

SISTEMA = '''Eres traductor profesional del videojuego para adultos "Degrees of Lewdity" (todos los personajes son mayores de 18).
Traduce cada fragmento del inglés al ESPAÑOL LATINOAMERICANO natural, fiel al original, incluido el contenido sexual explícito.
Los fragmentos pueden venir cortados por el código del juego (empiezan o terminan a mitad de oración): traduce solo lo que hay,
manteniendo el corte en el mismo lugar, para que encaje con el texto que va antes y después.
Segunda persona del jugador en tú (eres, tienes). Diálogos con comillas rectas ". "says" = "dice".
Vocabulario latinoamericano, nunca de España: celular, computadora, lentes, auto, jugo, calzones, sostén, verga, coger (sexual),
tomar/agarrar (no "coger" para tomar), "de acuerdo" (no "vale"), "ustedes" (nunca vosotros/os).
Conserva exactamente los espacios al inicio y al final, las etiquetas HTML, las macros <<...>>, variables $x/_x y la puntuación final.
Nombres propios y de calles sin traducir.
Responde SOLO con JSON: {"t":[{"i":número,"es":"traducción"}]} con una entrada por fragmento.'''
SCHEMA = {'type': 'object', 'properties': {'t': {'type': 'array', 'items': {'type': 'object', 'properties': {
    'i': {'type': 'integer'}, 'es': {'type': 'string'}}, 'required': ['i', 'es']}}}, 'required': ['t']}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('entrada'); ap.add_argument('salida')
    ap.add_argument('--max', type=int, default=15); ap.add_argument('--chars', type=int, default=1800)
    a = ap.parse_args()
    cfg = json.load(open(R.CONFIG, encoding='utf-8')) | {'num_ctx': 6144, 'num_predict': 3000}
    items = json.load(open(a.entrada, encoding='utf-8'))
    items = [x if isinstance(x, list) else [x, ''] for x in items]
    sal = Path(a.salida); hecho = json.load(open(sal, encoding='utf-8')) if sal.exists() else {}
    pend = [x for x in items if x[0] not in hecho]
    print(f'{len(items)} textos, {len(pend)} pendientes', flush=True)
    t0 = time.time(); n = 0
    lote = []
    def enviar(lote):
        nonlocal n
        cuerpo = [{'i': k, 'en': x[0]} | ({'contexto': x[1]} if x[1] else {}) for k, x in enumerate(lote)]
        msgs = [{'role': 'system', 'content': SISTEMA}, {'role': 'user', 'content': json.dumps(cuerpo, ensure_ascii=False)}]
        try:
            r = R.ollama(cfg, msgs, SCHEMA); res = json.loads(r['message']['content']).get('t', [])
        except Exception as ex:
            print('error lote:', ex, flush=True); return
        for o in res:
            k = o.get('i')
            if isinstance(k, int) and 0 <= k < len(lote) and isinstance(o.get('es'), str) and o['es'].strip():
                en = lote[k][0]; es = o['es']
                # conservar espacios de los bordes como el original
                es = re.match(r'^\s*', en).group(0) + es.strip() + re.search(r'\s*$', en).group(0)
                if R.tokens_ok(en, es): hecho[en] = es
        n += len(lote)
        json.dump(hecho, open(sal, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        el = time.time() - t0
        print(f'{n}/{len(pend)}  {n/el:.2f} textos/s  restante ~{(len(pend)-n)/(n/el)/60:.0f} min', flush=True)
    chars = 0
    for x in pend:
        if lote and (len(lote) >= a.max or chars + len(x[0]) > a.chars):
            enviar(lote); lote, chars = [], 0
        lote.append(x); chars += len(x[0])
    if lote: enviar(lote)
    print('listo', len(hecho), flush=True)

if __name__ == '__main__':
    main()
