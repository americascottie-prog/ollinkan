@echo off
REM Crea el programa Ollinkan.exe en la carpeta dist\Ollinkan
REM Se necesita PyInstaller (solo para crear el .exe, no es parte de la pagina):
REM     venv\Scripts\python.exe -m pip install pyinstaller
REM
REM --onedir: una carpeta con Ollinkan.exe adentro (abre mas rapido)
REM --add-data: copia las plantillas y las imagenes dentro del programa
REM La base de datos NO se copia: el .exe crea una nueva y vacia la primera vez

venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --onedir --name Ollinkan ^
    --add-data "templates;templates" ^
    --add-data "static;static" ^
    app.py

echo.
echo Listo: dist\Ollinkan\Ollinkan.exe
pause
