@echo off
echo ============================================
echo   Crear Tablas en PostgreSQL
echo ============================================
echo.
echo Este script creara las tablas necesarias
echo en la base de datos PostgreSQL
echo.

echo [1/2] Creando esquema (tablas)...
psql -h vps.yamboly.lat -p 2025 -U postgres -d farmacia_db -f sql\schema.sql

if %errorlevel% neq 0 (
    echo.
    echo ERROR: No se pudo crear el esquema
    echo Verifica que psql este instalado y accesible
    echo Instala PostgreSQL client desde: https://www.postgresql.org/download/
    pause
    exit /b 1
)

echo.
echo [2/2] Insertando datos de prueba...
psql -h vps.yamboly.lat -p 2025 -U postgres -d farmacia_db -f sql\seed_data.sql

echo.
echo ============================================
echo   Tablas creadas exitosamente!
echo ============================================
echo.
pause