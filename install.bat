@echo off
echo ============================================
echo   Instalacion de Medicamentos App
echo ============================================
echo.

echo [1/4] Verificando Python...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python no esta instalado
    echo Descarga Python desde: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo.
echo [2/4] Instalando dependencias...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: No se pudieron instalar las dependencias
    pause
    exit /b 1
)

echo.
echo [3/4] Verificando conexion a PostgreSQL...
python test_connection.py
if %errorlevel% neq 0 (
    echo.
    echo ADVERTENCIA: No se pudo conectar a PostgreSQL
    echo Verifica las credenciales en .env
    echo.
)

echo.
echo [4/4] Instalacion completada!
echo.
echo ============================================
echo   Proximos pasos:
echo ============================================
echo.
echo 1. Crear tablas en PostgreSQL:
echo    python setup_database.py
echo.
echo 2. Probar el sistema completo:
echo    python test_e2e.py
echo.
echo 3. Ejecutar la aplicacion:
echo    run.bat
echo.
pause
