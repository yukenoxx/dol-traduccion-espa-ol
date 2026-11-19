#!/bin/bash
# Espera a que termine la revisión (revision2) y lanza la pasada de las líneas con bloques <<if>>.
cd "/d/traduccion degress of lewdity/motor_nuevo"
until grep -q "^listo" salida/revision2.log; do sleep 60; done
cp salida/lineas_es.json salida/lineas_es_rev2.json
python -u corregir_lineas.py --qwen --entrada lineas_bloques.json --todas > salida/bloques.log 2>&1
