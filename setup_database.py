"""
Script para crear el esquema de base de datos usando Python
No requiere tener psql instalado
"""
import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()

PG_HOST = os.getenv('PG_HOST')
PG_PORT = os.getenv('PG_PORT')
PG_USER = os.getenv('PG_USER')
PG_PASSWORD = os.getenv('PG_PASSWORD')
PG_DATABASE = os.getenv('PG_DATABASE')

print("=" * 50)
print("  Crear Tablas en PostgreSQL")
print("=" * 50)
print()

print(f"Conectando a {PG_HOST}:{PG_PORT}/{PG_DATABASE}...")

try:
    # Conectar a la base de datos
    conn = psycopg2.connect(
        host=PG_HOST,
        port=PG_PORT,
        user=PG_USER,
        password=PG_PASSWORD,
        database=PG_DATABASE
    )
    conn.autocommit = True
    cursor = conn.cursor()
    
    print("✓ Conexión establecida")
    print()
    
    # Leer y ejecutar schema.sql
    print("[1/2] Creando tablas desde schema.sql...")
    with open('sql/schema.sql', 'r', encoding='utf-8') as f:
        schema_sql = f.read()
    
    cursor.execute(schema_sql)
    print("✓ Tablas creadas exitosamente")
    print()
    
    # Leer y ejecutar seed_data.sql
    print("[2/2] Insertando datos de prueba desde seed_data.sql...")
    with open('sql/seed_data.sql', 'r', encoding='utf-8') as f:
        seed_sql = f.read()
    
    cursor.execute(seed_sql)
    print("✓ Datos de prueba insertados")
    print()
    
    # Verificar tablas creadas
    cursor.execute("""
        SELECT table_name FROM information_schema.tables 
        WHERE table_schema = 'public'
        ORDER BY table_name
    """)
    tables = cursor.fetchall()
    
    print("Tablas creadas:")
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
        count = cursor.fetchone()[0]
        print(f"  - {table[0]}: {count} registros")
    
    cursor.close()
    conn.close()
    
    print()
    print("=" * 50)
    print("  ✓ Base de datos configurada correctamente!")
    print("=" * 50)
    print()
    print("Siguiente paso:")
    print("  Ejecuta: streamlit run app.py")
    print()
    
except FileNotFoundError as e:
    print(f"✗ Error: No se encontró el archivo SQL")
    print(f"  {e}")
    print("Asegúrate de ejecutar este script desde la raíz del proyecto")
    
except psycopg2.Error as e:
    print(f"✗ Error de PostgreSQL: {e}")
    print()
    print("Verifica:")
    print("  1. Que el servidor PostgreSQL esté accesible")
    print("  2. Que las credenciales en .env sean correctas")
    print("  3. Que la base de datos 'farmacia_db' exista")
    
except Exception as e:
    print(f"✗ Error inesperado: {e}")

input("\nPresiona Enter para continuar...")
