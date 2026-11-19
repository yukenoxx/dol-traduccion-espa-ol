@echo off
rem Retoma la cola de Qwen (bloques -> reintento lo -> huecos -> restante) donde quedo. Corre SIN ventana
rem (para que no se cierre por accidente). Progreso: salida\cola.log. Para detenerlo: PARAR_QWEN.bat
powershell -NoProfile -Command "if (Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'corregir_lineas\.py' -and $_.Name -ne 'powershell.exe' }) { 'Qwen ya esta corriendo.'; exit 1 }"
if errorlevel 1 ( pause & exit /b )
powershell -NoProfile -Command "Start-Process -WindowStyle Hidden -FilePath 'C:\Program Files\Git\usr\bin\bash.exe' -ArgumentList '\"/d/traduccion degress of lewdity/motor_nuevo/cola_qwen.sh\"'"
echo Qwen retomado (sin ventana). Progreso: salida\cola.log  -  Para detenerlo: PARAR_QWEN.bat
timeout /t 5
