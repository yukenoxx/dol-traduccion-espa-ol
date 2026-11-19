#!/bin/bash
# Espera al reintento de <<lo>> y traduce las líneas que empiezan o terminan con macro (<<He>> smiles...), que no
# entraron en ninguna tanda anterior.
cd "/d/traduccion degress of lewdity/motor_nuevo"
until grep -q "^listo" salida/reintento_lo.log 2>/dev/null; do sleep 60; done
cp salida/lineas_es.json salida/lineas_es_lo.json
python -u corregir_lineas.py --qwen --entrada huecos.json > salida/huecos.log 2>&1
