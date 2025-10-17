# 📱 Caso de Uso - Ejemplo Completo

## 🎯 Escenario: Cliente hace un pedido desde su móvil

### 👤 Personaje: María Rodríguez
- **Ubicación**: Lima, Perú
- **Necesidad**: Comprar medicamentos urgentes
- **Teléfono**: +51987654321

---

## 📋 Flujo Paso a Paso

### 1️⃣ María abre WhatsApp y envía su pedido

```
María → WhatsApp Business
Mensaje: "Hola, necesito:
- 2 cajas de Paracetamol 500mg
- 1 caja de Ibuprofeno 400mg

Nombre: María Rodríguez
Dirección: Jr. Las Flores 456, San Isidro"
```

**Código del pedido (JSON que se envía al webhook de n8n):**
```json
{
  "nombre": "María Rodríguez",
  "telefono": "+51987654321",
  "direccion": "Jr. Las Flores 456, San Isidro",
  "items": [
    {"codigo": "MED-001", "cantidad": 2},
    {"codigo": "MED-002", "cantidad": 1}
  ]
}
```

---

### 2️⃣ n8n recibe el pedido y procesa

```
┌─────────────────────────────────┐
│  Webhook n8n activado           │
│  POST /webhook/order            │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  Buscar cliente por teléfono    │
│  ¿+51987654321 existe?          │
│  → NO EXISTE                    │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  Crear nuevo cliente:           │
│  INSERT INTO clientes           │
│  - Nombre: María Rodríguez      │
│  - Tel: +51987654321            │
│  - Dir: Jr. Las Flores 456...   │
│  → Cliente ID: 5                │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  Verificar stock:               │
│  - MED-001: 100 disponibles ✓   │
│  - MED-002: 50 disponibles ✓    │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  Generar proforma:              │
│  - Paracetamol x2: $7.00        │
│  - Ibuprofeno x1: $4.20         │
│  TOTAL: $11.20                  │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  Enviar proforma a María        │
│  (WhatsApp o SMS)               │
└─────────────────────────────────┘
```

---

### 3️⃣ María confirma y paga

```
María recibe mensaje:
"Tu pedido: $11.20
🔗 Pagar con PayPal: https://paypal.com/checkout/ABC123"

María hace click → Página de PayPal
→ Ingresa credenciales
→ Confirma pago de $11.20
→ PayPal notifica a n8n (webhook confirm)
```

---

### 4️⃣ n8n registra el pedido en PostgreSQL

```sql
-- 1. Crear pedido
INSERT INTO pedidos (cliente_id, total, estado) 
VALUES (5, 11.20, 'pagado');
-- Pedido ID: 42

-- 2. Agregar items
INSERT INTO pedido_items (pedido_id, medicamento_id, cantidad, precio_unitario)
VALUES 
  (42, 1, 2, 3.50),  -- Paracetamol
  (42, 2, 1, 4.20);  -- Ibuprofeno

-- 3. Actualizar stock
UPDATE medicamentos SET stock = stock - 2 WHERE id = 1;
UPDATE medicamentos SET stock = stock - 1 WHERE id = 2;

-- 4. Registrar venta
INSERT INTO ventas (pedido_id, monto, fecha)
VALUES (42, 11.20, NOW());
```

---

### 5️⃣ Se genera el voucher con QR

```
┌─────────────────────────────────────────┐
│  VOUCHER DE VENTA                       │
│  Farmacia Digital                       │
│─────────────────────────────────────────│
│  Pedido #42                             │
│  Cliente: María Rodríguez               │
│  Tel: +51987654321                      │
│  Dirección: Jr. Las Flores 456...       │
│─────────────────────────────────────────│
│  DETALLE:                               │
│  • Paracetamol 500mg x2    $7.00        │
│  • Ibuprofeno 400mg x1     $4.20        │
│─────────────────────────────────────────│
│  TOTAL:                    $11.20       │
│─────────────────────────────────────────│
│            ┌───────────┐                │
│            │  QR CODE  │                │
│            │  pedido:42│                │
│            └───────────┘                │
└─────────────────────────────────────────┘
```

**El código QR contiene:**
```
pedido:42;monto:11.20;cliente:Maria Rodriguez
```

---

### 6️⃣ Se envía el voucher por WhatsApp

```
Twilio API Call:
POST https://api.twilio.com/2010-04-01/Accounts/{SID}/Messages.json
Body:
  From: whatsapp:+14155238886
  To: whatsapp:+51987654321
  MediaUrl: https://farmacia.com/vouchers/pedido_42.pdf
  Body: "¡Gracias por tu compra! 
         Tu pedido #42 está en camino.
         Llegará en 30-45 minutos.
         Total: $11.20 ✅"
```

---

### 7️⃣ María recibe confirmación

```
WhatsApp → María
━━━━━━━━━━━━━━━━━━━━
Farmacia Digital
━━━━━━━━━━━━━━━━━━━━

¡Gracias por tu compra! 

Tu pedido #42 está en camino.
Llegará en 30-45 minutos.

Total: $11.20 ✅

[📄 voucher_pedido_42.pdf]

━━━━━━━━━━━━━━━━━━━━
```

---

### 8️⃣ Dashboard Streamlit se actualiza

El administrador puede ver en tiempo real:

```
┌─────────────────────────────────────────┐
│  📊 PANEL DE VENTAS - Farmacia          │
├─────────────────────────────────────────┤
│  INVENTARIO:                            │
│  • Paracetamol: 98 unidades (↓2)        │
│  • Ibuprofeno: 49 unidades (↓1)         │
│  • Amoxicilina: 25 unidades             │
├─────────────────────────────────────────┤
│  VENTAS HOY:                            │
│  • Total ventas: $45.80                 │
│  • Pedidos: 4                           │
│  • Último: María Rodríguez ($11.20)     │
├─────────────────────────────────────────┤
│  GRÁFICO:                               │
│    ^                                    │
│ 50 |           ██                       │
│ 40 |        ██ ██                       │
│ 30 |     ██ ██ ██                       │
│ 20 |  ██ ██ ██ ██                       │
│ 10 |  ██ ██ ██ ██                       │
│  0 └─────────────────                   │
│     L  M  M  J  V  S  D                 │
└─────────────────────────────────────────┘
```

---

## 🔄 Estado Final del Sistema

### Base de Datos PostgreSQL:

**Tabla `clientes`:**
```
id | nombre           | telefono       | direccion
---+-----------------+----------------+------------------
5  | María Rodríguez | +51987654321   | Jr. Las Flores...
```

**Tabla `medicamentos`:**
```
id | codigo  | nombre          | precio | stock
---+---------+-----------------+--------+-------
1  | MED-001 | Paracetamol     | 3.50   | 98 ⬇
2  | MED-002 | Ibuprofeno      | 4.20   | 49 ⬇
3  | MED-003 | Amoxicilina     | 8.00   | 25
```

**Tabla `pedidos`:**
```
id | cliente_id | total | estado  | creado_en
---+------------+-------+---------+-------------------
42 | 5          | 11.20 | enviado | 2025-10-16 14:30
```

**Tabla `ventas`:**
```
id | pedido_id | monto | fecha
---+-----------+-------+-------------------
15 | 42        | 11.20 | 2025-10-16 14:30
```

---

## ✅ Beneficios del Sistema

### Para el Cliente (María):
- ✅ Pedido en 2 minutos desde WhatsApp
- ✅ Pago seguro con PayPal
- ✅ Comprobante digital con QR
- ✅ Entrega rápida (30-45 min)

### Para la Farmacia:
- ✅ Automatización completa
- ✅ Reducción de errores humanos
- ✅ Control de stock en tiempo real
- ✅ Dashboard de análisis
- ✅ Reportes automáticos

### Para el Desarrollador:
- ✅ Sistema modular y escalable
- ✅ Fácil mantenimiento
- ✅ Tecnologías modernas
- ✅ Totalmente personalizable

---

## 🎓 Flujo Simplificado en Streamlit (Sin n8n)

Para **probar sin n8n**, usa el formulario del sidebar:

```python
# En Streamlit app (sidebar):
nombre = "María Rodríguez"
telefono = "+51987654321"
direccion = "Jr. Las Flores 456, San Isidro"
items = '[{"codigo":"MED-001","cantidad":2}, {"codigo":"MED-002","cantidad":1}]'

# Click "Enviar pedido" →
# 1. Busca/crea cliente
# 2. Verifica stock
# 3. Calcula total
# 4. Click "Confirmar y pagar" →
# 5. Genera PDF con QR
# 6. Registra venta
# 7. Actualiza stock
# ✅ Listo!
```

---

## 📞 Próximos Pasos

1. **Ejecuta la app localmente**: `streamlit run app.py`
2. **Prueba el flujo completo**: Usa el sidebar para simular pedidos
3. **Configura n8n**: Sigue `n8n_workflow_example.md`
4. **Integra PayPal**: Obtén credenciales sandbox
5. **Conecta WhatsApp**: Configura Twilio
6. **Deploy a producción**: Streamlit Cloud o tu VPS

---

¿Necesitas ayuda? Revisa **[FAQ.md](FAQ.md)** 🆘
