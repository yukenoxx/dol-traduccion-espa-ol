#!/bin/bash
# Cola de la gráfica: bloques -> reintento <<lo>> -> huecos. Retomable: cada etapa terminada deja salida/etapa_*.ok
# y se salta al volver a correr; dentro de cada etapa, las líneas ya hechas no se repiten.
# Parar: PARAR_QWEN.bat. Seguir: SEGUIR_QWEN.bat. Progreso: salida/cola.log
# lanzado sin ventana (Start-Process) el bash no trae /usr/bin en el PATH: sin esto fallan cp, touch y date
export PATH="/usr/bin:/bin:$PATH"
cd "/d/traduccion degress of lewdity/motor_nuevo"
L=salida/cola.log
echo "== $(date '+%d/%m %H:%M') cola iniciada" >> $L
if [ ! -f salida/etapa_bloques.ok ]; then
  echo "== etapa 1/6: bloques" >> $L
  python -u corregir_lineas.py --qwen --entrada lineas_bloques.json --todas >> $L 2>&1 || exit 1
  cp salida/lineas_es.json salida/lineas_es_bloques.json && touch salida/etapa_bloques.ok
fi
if [ ! -f salida/etapa_lo.ok ]; then
  echo "== etapa 2/6: reintento <<lo>>" >> $L
  python -u hacer_reintento_lo.py >> $L 2>&1 || exit 1
  python -u corregir_lineas.py --qwen --rehacer salida/reintento_lo.json >> $L 2>&1 || exit 1
  cp salida/lineas_es.json salida/lineas_es_lo.json && touch salida/etapa_lo.ok
fi
if [ ! -f salida/etapa_huecos.ok ]; then
  echo "== etapa 3/6: huecos" >> $L
  python -u corregir_lineas.py --qwen --entrada huecos.json >> $L 2>&1 || exit 1
  cp salida/lineas_es.json salida/lineas_es_huecos.json && touch salida/etapa_huecos.ok
fi
if [ ! -f salida/etapa_restante.ok ]; then
  echo "== etapa 4/6: inglés restante (diálogos de widgets, listas)" >> $L
  python -u corregir_lineas.py --qwen --entrada restante.json --todas >> $L 2>&1 || exit 1
  cp salida/lineas_es.json salida/lineas_es_restante.json && touch salida/etapa_restante.ok
fi
if [ ! -f salida/etapa_descripciones.ok ]; then
  echo "== etapa 5/6: descripciones de ropa y objetos" >> $L
  python -u corregir_lineas.py --qwen --entrada descripciones.json --todas >> $L 2>&1 || exit 1
  cp salida/lineas_es.json salida/lineas_es_descripciones.json && touch salida/etapa_descripciones.ok
fi
if [ ! -f salida/etapa_reintento_ingles.ok ]; then
  echo "== etapa 6/6: reintento de líneas que quedaron en inglés" >> $L
  python -u hacer_reintento_ingles.py >> $L 2>&1 || exit 1
  python -u corregir_lineas.py --qwen --rehacer salida/reintento_ingles.json >> $L 2>&1 || exit 1
  cp salida/lineas_es.json salida/lineas_es_reintento_ingles.json && touch salida/etapa_reintento_ingles.ok
fi
if [ ! -f salida/etapa_vanilla.ok ]; then
  echo "== etapa 7: DoL vanilla 0.5.13.8 (líneas que no estaban en DoLPlus)" >> $L
  python -u corregir_lineas.py --qwen --entrada vanilla_qwen.json --todas >> $L 2>&1 || exit 1
  cp salida/lineas_es.json salida/lineas_es_vanilla.json && touch salida/etapa_vanilla.ok
fi
if [ ! -f salida/etapa_vanilla2.ok ]; then
  echo "== etapa 8: vanilla, segunda vuelta (rechazadas y lotes perdidos)" >> $L
  python -u corregir_lineas.py --qwen --entrada vanilla_qwen.json --todas >> $L 2>&1 || exit 1
  echo "== etapa 9: vanilla, rehacer las vetadas" >> $L
  python -u corregir_lineas.py --qwen --rehacer salida/vanilla_rehacer.json >> $L 2>&1 || exit 1
  cp salida/lineas_es.json salida/lineas_es_vanilla2.json && touch salida/etapa_vanilla2.ok
fi
if [ ! -f salida/etapa_codigo.ok ]; then
  echo "== etapa 10: textos dentro de código (JavaScript, macros)" >> $L
  python -u corregir_lineas.py --qwen --entrada codigo_qwen.json --todas >> $L 2>&1 || exit 1
  cp salida/lineas_es.json salida/lineas_es_codigo.json && touch salida/etapa_codigo.ok
fi
if [ ! -f salida/etapa_revision_total.ok ]; then
  echo "== etapa 11: revisión de calidad de TODO el vanilla (gramática española)" >> $L
  python -u corregir_lineas.py --qwen --rehacer salida/revision_total.json >> $L 2>&1 || exit 1
  cp salida/lineas_es.json salida/lineas_es_revision_total.json && touch salida/etapa_revision_total.ok
fi
if [ ! -f salida/etapa_ultima.ok ]; then
  echo "== etapa 13: última tanda (código, pasajes con inglés, rechazadas)" >> $L
  python -u corregir_lineas.py --qwen --entrada codigo_qwen2.json --todas >> $L 2>&1 || exit 1
  python -u corregir_lineas.py --qwen --rehacer salida/ultima_tanda.json >> $L 2>&1 || exit 1
  cp salida/lineas_es.json salida/lineas_es_ultima.json && touch salida/etapa_ultima.ok
fi
echo "== $(date '+%d/%m %H:%M') COLA TERMINADA" >> $L
