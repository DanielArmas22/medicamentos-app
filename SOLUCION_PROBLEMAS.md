# 🔧 Solución de Problemas - Creación de Pedidos

## ✅ Problema Resuelto: "No está creando el pedido"

### 🔍 Diagnóstico

El problema tenía varias causas:

1. **Constraint de validación de teléfono** ⚠️
2. **Error en query del reporte PDF** (columna inexistente)
3. **Falta de mensajes de depuración** para identificar errores

---

## 🛠️ Soluciones Implementadas

### 1. Formato de Teléfono ✅

**Problema**: La base de datos tiene un constraint `chk_telefono` que valida el formato del teléfono.

**Causa**: 
```sql
-- En el esquema de la BD existe:
CONSTRAINT chk_telefono CHECK (telefono ~ '^\+51[0-9]{9}$')
```

**Solución**: 
- Los teléfonos deben seguir el formato: `+51XXXXXXXXX` (código de país +51 seguido de 9 dígitos)
- El placeholder en la interfaz ya muestra el formato correcto: `+51999888777`

**Ejemplo de uso**:
```python
# ❌ INCORRECTO
telefono = "999888777"

# ✅ CORRECTO
telefono = "+51999888777"
```

---

### 2. Error en Reporte PDF ✅

**Problema**: KeyError al generar el reporte PDF.

**Causa**: Intentaba acceder a `row['cliente_telefono']` pero la columna se llama `telefono`.

**Código anterior**:
```python
# ❌ INCORRECTO
c.drawString(50, y, f"Pedido #{row['id']} | Cliente: {row['cliente_telefono']} | ...")
```

**Código corregido**:
```python
# ✅ CORRECTO
cliente_info = row.get('cliente_nombre', row.get('telefono', 'N/A'))
c.drawString(50, y, f"Pedido #{row['id']} | Cliente: {cliente_info} | ...")
```

---

### 3. Mejoras en Debugging ✅

Se agregaron mensajes de depuración en `db.py` para la función `crear_pedido_completo()`:

```python
def crear_pedido_completo(...):
    try:
        print(f"[DEBUG] Creando pedido - Cliente: {cliente_id}, Total: {total}, Items: {len(items)}")
        # ... código ...
        print(f"[DEBUG] Pedido creado con ID: {pedido_id}")
        # ... código ...
        print(f"[DEBUG] Todos los items insertados, haciendo commit...")
        conn.commit()
        print(f"[DEBUG] Commit exitoso!")
        return pedido_dict
    except Exception as e:
        print(f"[ERROR] crear_pedido_completo: {str(e)}")
        raise
```

---

### 4. Manejo de Errores Mejorado ✅

Se mejoró el manejo de excepciones en `app.py`:

```python
try:
    pedido = crear_pedido_completo(...)
    st.sidebar.info(f"✅ Pedido #{pedido['id']} creado")
    # ... resto del código ...
except Exception as e:
    st.sidebar.error(f"❌ Error al procesar pedido: {str(e)}")
    import traceback
    st.sidebar.code(traceback.format_exc(), language="python")
```

---

## 🧪 Test de Verificación

Se creó el archivo `test_crear_pedido.py` que verifica:

1. ✅ Creación/búsqueda de cliente
2. ✅ Obtención de medicamentos disponibles
3. ✅ Verificación de stock
4. ✅ Creación del pedido
5. ✅ Actualización automática de stock (trigger)

**Resultado del test**:
```
============================================================
✅ TEST COMPLETADO EXITOSAMENTE
============================================================

[4] Creando pedido en la base de datos...
[DEBUG] Creando pedido - Cliente: 13, Total: 25.0, Items: 1
[DEBUG] Pedido creado con ID: 6
[DEBUG] Insertando item 1: Med ID 3, Cant: 2
[DEBUG] Todos los items insertados, haciendo commit...
[DEBUG] Commit exitoso!
✅ Pedido creado exitosamente!

[5] Verificando actualización de stock (trigger)...
   - Stock anterior: 198
   - Stock actual: 196
   - Diferencia: 2
✅ El trigger actualizó correctamente el stock!
```

---

## 📝 Reglas de Validación de la Base de Datos

### Tabla `clientes`:
- **telefono**: Debe seguir el formato `+51XXXXXXXXX` (9 dígitos después de +51)
- **nombre**: Obligatorio, mínimo 2 caracteres
- **direccion**: Obligatorio
- **email**: Opcional, pero si se proporciona debe ser válido

### Tabla `pedidos`:
- **cliente_id**: Debe existir en tabla `clientes`
- **total**: Debe ser mayor a 0
- **estado**: Valores permitidos: `pendiente`, `completado`, `cancelado`

### Tabla `medicamentos`:
- **stock**: No puede ser negativo
- **precio**: Debe ser mayor a 0
- **activo**: Boolean (true/false)

---

## 🚀 Flujo Completo de Creación de Pedido

```
1. Usuario ingresa datos del cliente
   ↓
2. find_or_create_cliente() - Busca o crea cliente
   ↓
3. Usuario selecciona medicamentos y cantidades
   ↓
4. verificar_stock_disponible() - Valida stock
   ↓
5. crear_pedido_completo() - Crea pedido en estado "pendiente"
   ↓
6. TRIGGER automático actualiza stock (resta cantidades)
   ↓
7. completar_pedido() - Cambia estado a "completado"
   ↓
8. crear_voucher() - Genera voucher PDF con QR
   ↓
9. registrar_notificacion() - Registra notificación WhatsApp
   ↓
10. Usuario recibe voucher ✅
```

---

## 📱 Formato de Teléfonos Válidos

### ✅ Válidos:
- `+51987654321`
- `+51912345678`
- `+51999888777`

### ❌ Inválidos:
- `987654321` (falta código de país)
- `+5198765432` (solo 8 dígitos)
- `51987654321` (falta signo +)
- `+521987654321` (código de país incorrecto)

---

## 🔄 Triggers de Base de Datos

### 1. `trg_actualizar_fecha_modificacion`
Actualiza automáticamente `fecha_modificacion` en tablas relevantes.

### 2. `trg_actualizar_stock_pedido`
Actualiza el stock de medicamentos cuando se crea un `pedido_items`.

**Ejemplo**:
```sql
-- Al insertar en pedido_items
INSERT INTO pedido_items (pedido_id, medicamento_id, cantidad, precio_unitario)
VALUES (6, 3, 2, 12.50);

-- El trigger automáticamente ejecuta:
UPDATE medicamentos 
SET stock = stock - 2 
WHERE id = 3;
```

### 3. `trg_registrar_cambio_stock`
Registra todos los cambios de stock en `historial_stock` para auditoría.

---

## 💡 Recomendaciones

1. **Siempre usar el formato de teléfono correcto**: `+51XXXXXXXXX`
2. **Verificar stock antes de crear pedido**: Usar `verificar_stock_disponible()`
3. **Revisar logs de depuración**: Los mensajes `[DEBUG]` ayudan a identificar problemas
4. **Usar el test**: Ejecutar `test_crear_pedido.py` después de cambios en la BD
5. **Validar datos del cliente**: Nombre, teléfono y dirección son obligatorios

---

## 🆘 Si el Problema Persiste

1. **Verificar conexión a BD**:
   ```bash
   python -c "from db import get_connection; print('✅ Conexión OK' if get_connection() else '❌ Error')"
   ```

2. **Ejecutar test de pedidos**:
   ```bash
   python test_crear_pedido.py
   ```

3. **Verificar estructura de BD**:
   - Asegurarse que todas las tablas existan
   - Verificar que los triggers estén creados
   - Confirmar que hay medicamentos con stock disponible

4. **Revisar logs**:
   - Buscar mensajes `[DEBUG]` en la consola
   - Verificar errores de PostgreSQL en los logs del servidor

---

## 📊 Estado Actual

| Componente | Estado | Notas |
|-----------|--------|-------|
| `crear_pedido_completo()` | ✅ Funcionando | Con mensajes de debug |
| `completar_pedido()` | ✅ Funcionando | Actualiza estado y fecha |
| `crear_voucher()` | ✅ Funcionando | Genera PDF con QR |
| `registrar_notificacion()` | ✅ Funcionando | Registra en BD |
| Triggers de stock | ✅ Funcionando | Verificado en test |
| Reporte PDF | ✅ Funcionando | Corregido nombre de columna |
| Interfaz Streamlit | ✅ Funcionando | Running en http://localhost:8502 |

---

## 📅 Fecha de Última Actualización

**16 de octubre de 2025**

---

## 🆕 Problema Adicional Resuelto: KeyError 'Helvetica-Italic'

### 🔴 Síntoma
Al generar el reporte PDF aparecía el error:
```
KeyError: 'Helvetica-Italic'
File "reportlab/pdfbase/pdfmetrics.py", line 638, in getTypeFace
    return _typefaces[faceName]
```

### ✅ Causa
ReportLab usa **`Helvetica-Oblique`** para la cursiva de Helvetica, **NO** `Helvetica-Italic`.

### 🛠️ Solución
```python
# ❌ INCORRECTO
c.setFont("Helvetica-Italic", 8)

# ✅ CORRECTO
c.setFont("Helvetica-Oblique", 8)
```

### 📝 Regla General
- **Times**: Usa `Times-Italic` y `Times-BoldItalic` ✅
- **Helvetica**: Usa `Helvetica-Oblique` y `Helvetica-BoldOblique` ✅
- **Courier**: Usa `Courier-Oblique` y `Courier-BoldOblique` ✅

Ver archivo `FUENTES_PDF_REPORTLAB.md` para referencia completa.

---

**Desarrollado con ❤️ para Farmacia Digital**
