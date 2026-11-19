#!/bin/bash
# Espera a que termine la pasada de bloques y reintenta las líneas con <<lo>> mal usado.
cd "/d/traduccion degress of lewdity/motor_nuevo"
until grep -q "^listo" salida/bloques.log 2>/dev/null; do sleep 60; done
cp salida/lineas_es.json salida/lineas_es_bloques.json
python -u hacer_reintento_lo.py > salida/reintento_lo.log 2>&1
python -u corregir_lineas.py --qwen --rehacer salida/reintento_lo.json >> salida/reintento_lo.log 2>&1
