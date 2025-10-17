import os
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from dotenv import load_dotenv
from datetime import datetime, timedelta

load_dotenv()

PG_HOST = os.getenv('PG_HOST', 'localhost')
PG_PORT = os.getenv('PG_PORT', '5432')
PG_USER = os.getenv('PG_USER', 'postgres')
PG_PASSWORD = os.getenv('PG_PASSWORD', '')
PG_DATABASE = os.getenv('PG_DATABASE', 'farmacia_db')

url = URL.create(
    "postgresql+psycopg2",
    username=PG_USER,
    password=PG_PASSWORD,
    host=PG_HOST,
    port=PG_PORT,
    database=PG_DATABASE,
)

engine = create_engine(url, echo=False, future=True)

def get_connection():
    return engine.connect()

# ============================================
# GESTIÓN DE CLIENTES
# ============================================

def find_or_create_cliente(telefono, nombre, direccion, email=None):
    """Busca o crea un cliente. Marca como no nuevo si ya existe."""
    with get_connection() as conn:
        # Buscar cliente por teléfono
        res = conn.execute(
            text("SELECT * FROM clientes WHERE telefono = :t"), 
            {"t": telefono}
        ).fetchone()
        
        if res:
            cliente = dict(res._mapping)
            # Actualizar es_nuevo a FALSE si es compra recurrente
            if cliente['es_nuevo']:
                conn.execute(
                    text("UPDATE clientes SET es_nuevo = FALSE WHERE id = :id"),
                    {"id": cliente['id']}
                )
                conn.commit()
            return cliente
        
        # Crear nuevo cliente
        ins = conn.execute(
            text("""
                INSERT INTO clientes (telefono, nombre, direccion, email, es_nuevo) 
                VALUES (:t, :n, :d, :e, TRUE) 
                RETURNING *
            """),
            {"t": telefono, "n": nombre, "d": direccion, "e": email}
        )
        conn.commit()
        return dict(ins.fetchone()._mapping)


def get_cliente_info(cliente_id):
    """Obtiene información detallada del cliente incluyendo estadísticas."""
    with get_connection() as conn:
        # Información básica
        cliente = conn.execute(
            text("SELECT * FROM clientes WHERE id = :id"),
            {"id": cliente_id}
        ).fetchone()
        
        if not cliente:
            return None
        
        # Estadísticas desde vista
        stats = conn.execute(
            text("SELECT * FROM vista_analisis_clientes WHERE id = :id"),
            {"id": cliente_id}
        ).fetchone()
        
        result = dict(cliente._mapping)
        if stats:
            result['estadisticas'] = dict(stats._mapping)
        
        return result


# ============================================
# GESTIÓN DE MEDICAMENTOS
# ============================================

def get_medicamentos_activos():
    """Obtiene todos los medicamentos activos."""
    with get_connection() as conn:
        rows = conn.execute(
            text("SELECT * FROM medicamentos WHERE activo = TRUE ORDER BY nombre")
        ).fetchall()
        return [dict(r._mapping) for r in rows]


def get_medicamentos_by_codigos(codigos):
    """Obtiene medicamentos por lista de códigos de barras."""
    with get_connection() as conn:
        rows = conn.execute(
            text("SELECT * FROM medicamentos WHERE codigo_barras = ANY(:codes) AND activo = TRUE"),
            {"codes": list(codigos)}
        ).fetchall()
        return [dict(r._mapping) for r in rows]


def get_medicamentos_by_ids(ids):
    """Obtiene medicamentos por IDs."""
    with get_connection() as conn:
        rows = conn.execute(
            text("SELECT * FROM medicamentos WHERE id = ANY(:ids) AND activo = TRUE"),
            {"ids": list(ids)}
        ).fetchall()
        return [dict(r._mapping) for r in rows]


def get_alertas_stock():
    """Obtiene medicamentos con stock bajo usando la vista."""
    with get_connection() as conn:
        rows = conn.execute(
            text("SELECT * FROM vista_alertas_stock WHERE nivel_alerta IN ('CRÍTICO', 'BAJO', 'ADVERTENCIA')")
        ).fetchall()
        return [dict(r._mapping) for r in rows]


def verificar_stock_disponible(medicamento_id, cantidad):
    """Verifica si hay stock suficiente para un medicamento."""
    with get_connection() as conn:
        result = conn.execute(
            text("SELECT stock FROM medicamentos WHERE id = :id AND activo = TRUE"),
            {"id": medicamento_id}
        ).fetchone()
        
        if not result:
            return False
        
        return result[0] >= cantidad


# ============================================
# GESTIÓN DE PEDIDOS
# ============================================

def crear_pedido_completo(cliente_id, items, total, direccion_entrega, metodo_pago='paypal', id_transaccion=None):
    """
    Crea un pedido completo con sus items.
    Los triggers de la BD actualizarán automáticamente el stock.
    """
    try:
        with get_connection() as conn:
            # Calcular fecha estimada de entrega (48 horas)
            fecha_estimada = datetime.now() + timedelta(hours=48)
            
            print(f"[DEBUG] Creando pedido - Cliente: {cliente_id}, Total: {total}, Items: {len(items)}")
            
            # Crear pedido
            pedido = conn.execute(
                text("""
                    INSERT INTO pedidos (
                        cliente_id, total, direccion_entrega, estado, 
                        metodo_pago, id_transaccion_paypal, fecha_entrega_estimada
                    ) 
                    VALUES (:c, :t, :d, 'pendiente', :mp, :itp, :fe) 
                    RETURNING *
                """),
                {
                    "c": cliente_id, 
                    "t": total, 
                    "d": direccion_entrega,
                    "mp": metodo_pago,
                    "itp": id_transaccion,
                    "fe": fecha_estimada
                }
            ).fetchone()
            
            if not pedido:
                raise Exception("No se pudo crear el pedido")
            
            pedido_dict = dict(pedido._mapping)
            pedido_id = pedido_dict['id']
            
            print(f"[DEBUG] Pedido creado con ID: {pedido_id}")
            
            # Insertar items (el trigger actualizará el stock automáticamente)
            for idx, item in enumerate(items):
                print(f"[DEBUG] Insertando item {idx+1}: Med ID {item['medicamento_id']}, Cant: {item['cantidad']}")
                conn.execute(
                    text("""
                        INSERT INTO pedido_items (pedido_id, medicamento_id, cantidad, precio_unitario) 
                        VALUES (:p, :m, :q, :pr)
                    """),
                    {
                        "p": pedido_id, 
                        "m": item['medicamento_id'], 
                        "q": item['cantidad'], 
                        "pr": item['precio_unitario']
                    }
                )
            
            print(f"[DEBUG] Todos los items insertados, haciendo commit...")
            conn.commit()
            print(f"[DEBUG] Commit exitoso!")
            
            return pedido_dict
    except Exception as e:
        print(f"[ERROR] crear_pedido_completo: {str(e)}")
        raise


def actualizar_estado_pedido(pedido_id, nuevo_estado, id_transaccion=None):
    """Actualiza el estado de un pedido."""
    with get_connection() as conn:
        if id_transaccion:
            conn.execute(
                text("""
                    UPDATE pedidos 
                    SET estado = :estado, id_transaccion_paypal = :itp 
                    WHERE id = :id
                """),
                {"estado": nuevo_estado, "itp": id_transaccion, "id": pedido_id}
            )
        else:
            conn.execute(
                text("UPDATE pedidos SET estado = :estado WHERE id = :id"),
                {"estado": nuevo_estado, "id": pedido_id}
            )
        conn.commit()


def completar_pedido(pedido_id):
    """Marca un pedido como completado y registra fecha de entrega."""
    with get_connection() as conn:
        conn.execute(
            text("""
                UPDATE pedidos 
                SET estado = 'completado', fecha_entrega_real = CURRENT_TIMESTAMP 
                WHERE id = :id
            """),
            {"id": pedido_id}
        )
        conn.commit()


def get_pedido_con_items(pedido_id):
    """Obtiene un pedido con todos sus items."""
    with get_connection() as conn:
        # Pedido
        pedido = conn.execute(
            text("SELECT * FROM pedidos WHERE id = :id"),
            {"id": pedido_id}
        ).fetchone()
        
        if not pedido:
            return None
        
        # Items del pedido
        items = conn.execute(
            text("""
                SELECT pi.*, m.nombre as medicamento_nombre 
                FROM pedido_items pi
                JOIN medicamentos m ON pi.medicamento_id = m.id
                WHERE pi.pedido_id = :id
            """),
            {"id": pedido_id}
        ).fetchall()
        
        result = dict(pedido._mapping)
        result['items'] = [dict(i._mapping) for i in items]
        
        return result


# ============================================
# VOUCHERS
# ============================================

def crear_voucher(pedido_id, voucher_id, codigo_qr, url_voucher=None):
    """Crea un registro de voucher en la base de datos."""
    with get_connection() as conn:
        voucher = conn.execute(
            text("""
                INSERT INTO vouchers (voucher_id, pedido_id, codigo_qr, url_voucher) 
                VALUES (:vid, :pid, :qr, :url) 
                RETURNING *
            """),
            {"vid": voucher_id, "pid": pedido_id, "qr": codigo_qr, "url": url_voucher}
        ).fetchone()
        conn.commit()
        return dict(voucher._mapping)


def actualizar_voucher_url(pedido_id, url_voucher):
    """Actualiza la URL del voucher en el pedido."""
    with get_connection() as conn:
        conn.execute(
            text("UPDATE pedidos SET voucher_url = :url WHERE id = :id"),
            {"url": url_voucher, "id": pedido_id}
        )
        conn.commit()


# ============================================
# NOTIFICACIONES
# ============================================

def registrar_notificacion(pedido_id, cliente_id, tipo, canal, mensaje, estado='pendiente'):
    """Registra una notificación enviada."""
    with get_connection() as conn:
        notif = conn.execute(
            text("""
                INSERT INTO notificaciones (pedido_id, cliente_id, tipo, canal, mensaje, estado) 
                VALUES (:p, :c, :t, :ch, :m, :e) 
                RETURNING *
            """),
            {"p": pedido_id, "c": cliente_id, "t": tipo, "ch": canal, "m": mensaje, "e": estado}
        ).fetchone()
        conn.commit()
        return dict(notif._mapping)


def actualizar_estado_notificacion(notif_id, nuevo_estado):
    """Actualiza el estado de una notificación."""
    with get_connection() as conn:
        conn.execute(
            text("""
                UPDATE notificaciones 
                SET estado = :estado, fecha_entrega = CURRENT_TIMESTAMP 
                WHERE id = :id
            """),
            {"estado": nuevo_estado, "id": notif_id}
        )
        conn.commit()


# ============================================
# REPORTES Y ANALÍTICAS
# ============================================

def get_ventas_diarias(fecha_inicio=None, fecha_fin=None):
    """Obtiene ventas diarias usando la vista."""
    with get_connection() as conn:
        if fecha_inicio and fecha_fin:
            rows = conn.execute(
                text("""
                    SELECT * FROM vista_ventas_diarias 
                    WHERE fecha BETWEEN :fi AND :ff
                    ORDER BY fecha DESC
                """),
                {"fi": fecha_inicio, "ff": fecha_fin}
            ).fetchall()
        else:
            rows = conn.execute(
                text("SELECT * FROM vista_ventas_diarias ORDER BY fecha DESC LIMIT 30")
            ).fetchall()
        
        return [dict(r._mapping) for r in rows]


def get_medicamentos_top(limit=10):
    """Obtiene los medicamentos más vendidos."""
    with get_connection() as conn:
        rows = conn.execute(
            text("SELECT * FROM vista_medicamentos_top LIMIT :lim"),
            {"lim": limit}
        ).fetchall()
        return [dict(r._mapping) for r in rows]


def get_historial_stock(medicamento_id=None, limit=50):
    """Obtiene el historial de movimientos de stock."""
    with get_connection() as conn:
        if medicamento_id:
            rows = conn.execute(
                text("""
                    SELECT hs.*, m.nombre as medicamento_nombre 
                    FROM historial_stock hs
                    JOIN medicamentos m ON hs.medicamento_id = m.id
                    WHERE hs.medicamento_id = :mid
                    ORDER BY hs.fecha_movimiento DESC
                    LIMIT :lim
                """),
                {"mid": medicamento_id, "lim": limit}
            ).fetchall()
        else:
            rows = conn.execute(
                text("""
                    SELECT hs.*, m.nombre as medicamento_nombre 
                    FROM historial_stock hs
                    JOIN medicamentos m ON hs.medicamento_id = m.id
                    ORDER BY hs.fecha_movimiento DESC
                    LIMIT :lim
                """),
                {"lim": limit}
            ).fetchall()
        
        return [dict(r._mapping) for r in rows]


def get_estadisticas_generales():
    """Obtiene estadísticas generales del sistema."""
    with get_connection() as conn:
        stats = {}
        
        # Total clientes
        stats['total_clientes'] = conn.execute(
            text("SELECT COUNT(*) FROM clientes WHERE activo = TRUE")
        ).scalar()
        
        # Clientes nuevos
        stats['clientes_nuevos'] = conn.execute(
            text("SELECT COUNT(*) FROM clientes WHERE es_nuevo = TRUE AND activo = TRUE")
        ).scalar()
        
        # Total medicamentos
        stats['total_medicamentos'] = conn.execute(
            text("SELECT COUNT(*) FROM medicamentos WHERE activo = TRUE")
        ).scalar()
        
        # Total pedidos
        stats['total_pedidos'] = conn.execute(
            text("SELECT COUNT(*) FROM pedidos")
        ).scalar()
        
        # Pedidos completados
        stats['pedidos_completados'] = conn.execute(
            text("SELECT COUNT(*) FROM pedidos WHERE estado = 'completado'")
        ).scalar()
        
        # Venta total
        stats['venta_total'] = conn.execute(
            text("SELECT COALESCE(SUM(total), 0) FROM pedidos WHERE estado = 'completado'")
        ).scalar() or 0
        
        # Ticket promedio
        stats['ticket_promedio'] = conn.execute(
            text("SELECT COALESCE(AVG(total), 0) FROM pedidos WHERE estado = 'completado'")
        ).scalar() or 0
        
        # Alertas de stock
        stats['alertas_stock'] = conn.execute(
            text("SELECT COUNT(*) FROM vista_alertas_stock WHERE nivel_alerta IN ('CRÍTICO', 'BAJO')")
        ).scalar()
        
        return stats
