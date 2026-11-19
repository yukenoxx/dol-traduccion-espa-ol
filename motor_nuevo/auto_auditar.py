"""Auditoría automática de lo que Qwen va escribiendo (para la revisión periódica sin intervención):
corre revisar_qwen.py, veta lo marcado (inglés sin traducir, comillas, texto omitido/agregado, nombres, vosotros...)
salvo lo que es solo "español de España" (lo corrige la regla latina) o solo números, y deja UNA línea de resumen en
PENDIENTES_VANILLA.md. Si Qwen no está corriendo y la cola no terminó, lo relanza oculto.
Uso: python auto_auditar.py"""
import json, re, subprocess, sys, time, glob, os
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).parent; S = M / 'salida'

def corriendo():
    r = subprocess.run(['powershell', '-NoProfile', '-Command',
        "(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'corregir_lineas' -and $_.Name -ne 'powershell.exe' }).Count"],
        capture_output=True, text=True)
    try: return int((r.stdout or '0').strip() or 0) > 0
    except ValueError: return False

log = (S / 'cola.log').read_text(encoding='utf-8', errors='replace').splitlines()
ult = next((l for l in reversed(log) if re.match(r'\d+/\d+', l)), '')
terminada = bool(log) and 'COLA TERMINADA' in log[-1]
relanzado = ''
if not terminada and not corriendo():
    subprocess.run(['powershell', '-NoProfile', '-Command',
        "Start-Process -WindowStyle Hidden -FilePath 'C:\\Program Files\\Git\\usr\\bin\\bash.exe' -ArgumentList '\"/d/traduccion degress of lewdity/motor_nuevo/cola_qwen.sh\"'"])
    relanzado = ' | RELANZADO'
subprocess.run([sys.executable, str(M / 'revisar_qwen.py'), '--muestra', '0'], capture_output=True, text=True, cwd=M)
f = max(glob.glob(str(S / 'auditoria' / '*.json')), key=os.path.getmtime)
marc = json.load(open(f, encoding='utf-8'))
v = json.load(open(S / 'vetadas.json', encoding='utf-8')); n0 = len(v)
for it in marc:
    mot = it['motivos']
    if it['es'] == it['en']: continue
    if mot == ['español de España'] and not re.search(r'\b(os|vosotr\w*|vuestr\w*)\b', it['es']): continue
    if all(r.startswith('números') for r in mot): continue
    if all(r.startswith('comillas') for r in mot): continue   # el armado repara o descarta las comillas solo
    v[it['en']] = it['es']
json.dump(v, open(S / 'vetadas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
linea = f"- {time.strftime('%d/%m %H:%M')} auto: {ult or '(sin progreso)'} | marcadas {len(marc)} | vetadas +{len(v) - n0} (total {len(v)}){' | COLA TERMINADA' if terminada else ''}{relanzado}"
with open(M / 'PENDIENTES_VANILLA.md', 'a', encoding='utf-8') as fp: fp.write(linea + '\n')
print(linea)
