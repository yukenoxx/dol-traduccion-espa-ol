@echo off
rem Detiene la traduccion con Qwen y libera la grafica. Lo hecho queda guardado; SEGUIR_QWEN.bat retoma.
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'cola_qwen\.sh|corregir_lineas\.py' -and $_.Name -ne 'powershell.exe' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue; 'detenido ' + $_.Name }"
ollama stop qwen3.5:9b-q4_K_M >nul 2>&1
echo.
echo Qwen detenido. La grafica esta libre. Para seguir despues: SEGUIR_QWEN.bat
pause
