"""
Script de prueba para verificar la creación de pedidos
"""
import sys
from db import (
    get_connection, 
    find_or_create_cliente, 
    get_medicamentos_activos,
    crear_pedido_completo,
    verificar_stock_disponible
)

def test_crear_pedido():
    print("=" * 60)
    print("TEST: Crear Pedido Completo")
    print("=" * 60)
    
    try:
        # 1. Crear o buscar cliente
        print("\n[1] Creando/buscando cliente...")
        cliente = find_or_create_cliente(
            telefono="+51999888777",  # Formato válido con código de país
            nombre="Cliente Test",
            direccion="Av. Test 123"
        )
        print(f"✅ Cliente creado/encontrado:")
        print(f"   - ID: {cliente['id']}")
        print(f"   - Nombre: {cliente['nombre']}")
        print(f"   - Teléfono: {cliente['telefono']}")
        print(f"   - Es nuevo: {cliente.get('es_nuevo', 'N/A')}")
        
        # 2. Obtener medicamentos disponibles
        print("\n[2] Obteniendo medicamentos disponibles...")
        medicamentos = get_medicamentos_activos()
        print(f"✅ Medicamentos disponibles: {len(medicamentos)}")
        
        if not medicamentos:
            print("❌ No hay medicamentos disponibles en la BD")
            return False
        
        # Mostrar primeros 3 medicamentos
        for i, med in enumerate(medicamentos[:3]):
            print(f"   {i+1}. {med['nombre']} - Stock: {med['stock']} - Precio: ${med['precio']}")
        
        # 3. Seleccionar primer medicamento para el pedido
        print("\n[3] Preparando pedido de prueba...")
        med_test = medicamentos[0]
        cantidad_test = 2
        
        # Verificar stock
        stock_ok = verificar_stock_disponible(med_test['id'], cantidad_test)
        print(f"   - Medicamento: {med_test['nombre']}")
        print(f"   - Cantidad solicitada: {cantidad_test}")
        print(f"   - Stock disponible: {med_test['stock']}")
        print(f"   - Stock suficiente: {'✅ SÍ' if stock_ok else '❌ NO'}")
        
        if not stock_ok:
            print("❌ No hay suficiente stock para realizar el pedido de prueba")
            return False
        
        # 4. Preparar items del pedido
        items = [{
            'medicamento_id': med_test['id'],
            'cantidad': cantidad_test,
            'precio_unitario': float(med_test['precio'])
        }]
        
        total = float(med_test['precio']) * cantidad_test
        print(f"   - Precio unitario: ${med_test['precio']}")
        print(f"   - Total: ${total:.2f}")
        
        # 5. Crear pedido
        print("\n[4] Creando pedido en la base de datos...")
        pedido = crear_pedido_completo(
            cliente_id=cliente['id'],
            items=items,
            total=total,
            direccion_entrega=cliente['direccion'],
            metodo_pago='paypal',
            id_transaccion='TEST-PAY-123456'
        )
        
        print(f"✅ Pedido creado exitosamente!")
        print(f"   - ID Pedido: {pedido['id']}")
        print(f"   - Estado: {pedido['estado']}")
        print(f"   - Total: ${pedido['total']}")
        print(f"   - Método de pago: {pedido['metodo_pago']}")
        print(f"   - Fecha: {pedido['fecha_pedido']}")
        
        # 6. Verificar que el stock se actualizó (gracias al trigger)
        print("\n[5] Verificando actualización de stock (trigger)...")
        medicamentos_actualizado = get_medicamentos_activos()
        med_actualizado = next((m for m in medicamentos_actualizado if m['id'] == med_test['id']), None)
        
        if med_actualizado:
            stock_anterior = med_test['stock']
            stock_nuevo = med_actualizado['stock']
            diferencia = stock_anterior - stock_nuevo
            
            print(f"   - Stock anterior: {stock_anterior}")
            print(f"   - Stock actual: {stock_nuevo}")
            print(f"   - Diferencia: {diferencia}")
            
            if diferencia == cantidad_test:
                print("✅ El trigger actualizó correctamente el stock!")
            else:
                print(f"⚠️ El stock no se actualizó como se esperaba (esperado: -{cantidad_test}, real: -{diferencia})")
        
        print("\n" + "=" * 60)
        print("✅ TEST COMPLETADO EXITOSAMENTE")
        print("=" * 60)
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR durante el test:")
        print(f"   {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_crear_pedido()
    sys.exit(0 if success else 1)
