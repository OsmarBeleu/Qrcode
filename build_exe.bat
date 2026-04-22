@echo off
python -m pip install -r requirements.txt
python -m pip install pyinstaller
pyinstaller --onefile --windowed qrcode_generator.py
if %ERRORLEVEL% EQU 0 (
  echo Executavel gerado em dist\qrcode_generator.exe
) else (
  echo Erro ao gerar o executavel.
)
pause
