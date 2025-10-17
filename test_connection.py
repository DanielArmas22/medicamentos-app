"""
Script de prueba para verificar conexión a PostgreSQL
"""
import os
from dotenv import load_dotenv

load_dotenv()

PG_HOST = os.getenv('PG_HOST')
PG_PORT = os.getenv('PG_PORT')
PG_USER = os.getenv('PG_USER')
PG_PASSWORD = os.getenv('PG_PASSWORD')
PG_DATABASE = os.getenv('PG_DATABASE')

print(f"Intentando conectar a PostgreSQL...")
print(f"Host: {PG_HOST}:{PG_PORT}")
print(f"Database: {PG_DATABASE}")
print(f"User: {PG_USER}")

try:
    import psycopg2
    conn = psycopg2.connect(
        host=PG_HOST,
        port=PG_PORT,
        user=PG_USER,
        password=PG_PASSWORD,
        database=PG_DATABASE
    )
    print("✓ Conexión exitosa!")
    
    # Probar una consulta simple
    cursor = conn.cursor()
    cursor.execute("SELECT version();")
    version = cursor.fetchone()
    print(f"PostgreSQL version: {version[0]}")
    
    # Verificar si existen las tablas
    cursor.execute("""
        SELECT table_name FROM information_schema.tables 
        WHERE table_schema = 'public'
    """)
    tables = cursor.fetchall()
    print(f"\nTablas encontradas: {[t[0] for t in tables]}")
    
    cursor.close()
    conn.close()
    
except ImportError:
    print("✗ Error: psycopg2 no está instalado")
    print("Instala las dependencias con: pip install -r requirements.txt")
except Exception as e:
    print(f"✗ Error de conexión: {e}")
