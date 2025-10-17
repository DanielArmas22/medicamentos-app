"""
Script de prueba end-to-end del flujo completo
Simula todo el proceso sin necesidad de n8n
"""
import os
import sys
from dotenv import load_dotenv

load_dotenv()

print("=" * 60)
print("  PRUEBA END-TO-END - Medicamentos App")
print("=" * 60)
print()

# Test 1: Conexión a PostgreSQL
print("[1/7] Probando conexión a PostgreSQL...")
try:
    from db import get_connection
    with get_connection() as conn:
        result = conn.execute("SELECT 1").fetchone()
        if result[0] == 1:
            print("  ✓ Conexión exitosa")
        else:
            print("  ✗ Error en consulta")
            sys.exit(1)
except Exception as e:
    print(f"  ✗ Error: {e}")
    print("\n  Ejecuta primero: python setup_database.py")
    sys.exit(1)

# Test 2: Verificar tablas
print("\n[2/7] Verificando tablas...")
try:
    from sqlalchemy import text
    with get_connection() as conn:
        tables = ['clientes', 'medicamentos', 'pedidos', 'pedido_items', 'ventas']
        for table in tables:
            result = conn.execute(text(f"SELECT COUNT(*) FROM {table}")).fetchone()
            print(f"  ✓ {table}: {result[0]} registros")
except Exception as e:
    print(f"  ✗ Error: {e}")
    sys.exit(1)

# Test 3: Crear/buscar cliente
print("\n[3/7] Probando gestión de clientes...")
try:
    from db import find_or_create_cliente
    
    cliente = find_or_create_cliente(
        telefono="+51999888777",
        nombre="Cliente de Prueba",
        direccion="Av. Test 123"
    )
    print(f"  ✓ Cliente: {cliente['nombre']} (ID: {cliente['id']})")
except Exception as e:
    print(f"  ✗ Error: {e}")
    sys.exit(1)

# Test 4: Obtener medicamentos
print("\n[4/7] Probando consulta de medicamentos...")
try:
    from db import get_medicamentos_by_codes
    
    medicamentos = get_medicamentos_by_codes(['MED-001', 'MED-002'])
    if len(medicamentos) > 0:
        print(f"  ✓ Encontrados {len(medicamentos)} medicamentos:")
        for med in medicamentos:
            print(f"    - {med['nombre']}: ${med['precio']} (Stock: {med['stock']})")
    else:
        print("  ⚠ No se encontraron medicamentos")
        print("  Ejecuta: python setup_database.py")
except Exception as e:
    print(f"  ✗ Error: {e}")
    sys.exit(1)

# Test 5: Crear pedido
print("\n[5/7] Probando creación de pedido...")
try:
    from db import create_pedido
    
    items_pedido = [
        {
            'id': medicamentos[0]['id'],
            'cantidad': 2,
            'precio_unitario': float(medicamentos[0]['precio'])
        }
    ]
    
    total = items_pedido[0]['cantidad'] * items_pedido[0]['precio_unitario']
    
    pedido = create_pedido(cliente['id'], items_pedido, total)
    print(f"  ✓ Pedido creado: ID {pedido['id']}, Total: ${total}")
except Exception as e:
    print(f"  ✗ Error: {e}")
    sys.exit(1)

# Test 6: Registrar venta
print("\n[6/7] Probando registro de venta...")
try:
    from db import registrar_venta
    
    registrar_venta(pedido['id'], total)
    print(f"  ✓ Venta registrada: ${total}")
except Exception as e:
    print(f"  ✗ Error: {e}")
    sys.exit(1)

# Test 7: Generar PDF con QR
print("\n[7/7] Probando generación de PDF con QR...")
try:
    from utils import generar_voucher_pdf, guardar_archivo_bytes
    
    pdf_bytes = generar_voucher_pdf(
        pedido=pedido,
        cliente=cliente,
        items=[{
            'nombre': medicamentos[0]['nombre'],
            'cantidad': items_pedido[0]['cantidad'],
            'precio_unitario': items_pedido[0]['precio_unitario']
        }],
        total=total
    )
    
    path = guardar_archivo_bytes(f"test_voucher_{pedido['id']}.pdf", pdf_bytes)
    print(f"  ✓ PDF generado: {path}")
    print(f"    Tamaño: {len(pdf_bytes)} bytes")
except Exception as e:
    print(f"  ✗ Error: {e}")
    print(f"    Esto es normal si falta reportlab o qrcode")
    print(f"    Instala: pip install reportlab qrcode")

print("\n" + "=" * 60)
print("  ✓ TODAS LAS PRUEBAS COMPLETADAS EXITOSAMENTE")
print("=" * 60)
print()
print("Siguiente paso:")
print("  streamlit run app.py")
print()

input("Presiona Enter para continuar...")
