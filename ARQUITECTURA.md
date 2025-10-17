# 🏗️ Arquitectura del Sistema - Medicamentos App

## 📐 Diagrama de Flujo Completo

```
┌─────────────────┐
│  Dispositivo    │
│  Móvil          │
│  (Cliente)      │
└────────┬────────┘
         │
         │ POST /webhook/order
         │ {nombre, telefono, direccion, items[]}
         ▼
┌─────────────────────────────────────────────────┐
│              n8n Workflow                        │
│  ┌──────────────────────────────────────────┐   │
│  │ 1. Webhook Receiver                      │   │
│  │    Recibe pedido desde móvil             │   │
│  └────────────┬─────────────────────────────┘   │
│               │                                  │
│  ┌────────────▼─────────────────────────────┐   │
│  │ 2. Buscar/Crear Cliente (PostgreSQL)     │   │
│  │    IF cliente existe → usar existente    │   │
│  │    ELSE → INSERT nuevo cliente           │   │
│  └────────────┬─────────────────────────────┘   │
│               │                                  │
│  ┌────────────▼─────────────────────────────┐   │
│  │ 3. Verificar Stock (PostgreSQL)          │   │
│  │    SELECT medicamentos WHERE codigo IN() │   │
│  │    Validar disponibilidad                │   │
│  └────────────┬─────────────────────────────┘   │
│               │                                  │
│  ┌────────────▼─────────────────────────────┐   │
│  │ 4. Generar Proforma                      │   │
│  │    Calcular: precio * cantidad           │   │
│  │    Total = SUM(subtotales)               │   │
│  └────────────┬─────────────────────────────┘   │
│               │                                  │
│  ┌────────────▼─────────────────────────────┐   │
│  │ 5. Crear Orden PayPal (API REST)         │   │
│  │    POST /v2/checkout/orders              │   │
│  │    → Retorna approval_url                │   │
│  └────────────┬─────────────────────────────┘   │
│               │                                  │
│  ┌────────────▼─────────────────────────────┐   │
│  │ 6. Esperar Confirmación de Pago          │   │
│  │    Webhook /paypal_confirm               │   │
│  │    Capturar pago: /v2/checkout/capture   │   │
│  └────────────┬─────────────────────────────┘   │
│               │                                  │
│  ┌────────────▼─────────────────────────────┐   │
│  │ 7. Registrar Pedido (PostgreSQL)         │   │
│  │    INSERT INTO pedidos                   │   │
│  │    INSERT INTO pedido_items              │   │
│  │    UPDATE medicamentos SET stock-=qty    │   │
│  │    INSERT INTO ventas                    │   │
│  └────────────┬─────────────────────────────┘   │
│               │                                  │
│  ┌────────────▼─────────────────────────────┐   │
│  │ 8. Generar Voucher PDF + QR              │   │
│  │    Llamar microservicio o Function       │   │
│  │    QR contiene: pedido_id + monto        │   │
│  └────────────┬─────────────────────────────┘   │
│               │                                  │
│  ┌────────────▼─────────────────────────────┐   │
│  │ 9. Enviar WhatsApp (Twilio API)          │   │
│  │    POST /Messages                        │   │
│  │    media_url: voucher.pdf                │   │
│  │    to: whatsapp:+51xxxxxxxxx             │   │
│  └──────────────────────────────────────────┘   │
└─────────────────────────────────────────────────┘
                       │
                       │ Datos de ventas
                       ▼
         ┌─────────────────────────┐
         │   PostgreSQL Database   │
         │  ┌──────────────────┐   │
         │  │ clientes         │   │
         │  │ medicamentos     │   │
         │  │ pedidos          │   │
         │  │ pedido_items     │   │
         │  │ ventas           │   │
         │  └──────────────────┘   │
         └───────────┬─────────────┘
                     │
                     │ Consultas SQL
                     ▼
         ┌─────────────────────────┐
         │  Streamlit Dashboard    │
         │  ┌──────────────────┐   │
         │  │ • Inventario     │   │
         │  │ • Ventas         │   │
         │  │ • Gráficos       │   │
         │  │ • Reportes PDF   │   │
         │  └──────────────────┘   │
         └─────────────────────────┘
                     │
                     ▼
              ┌─────────────┐
              │  Usuario    │
              │  Administra │
              └─────────────┘
```

## 🗂️ Estructura de Base de Datos

```sql
┌─────────────────┐
│   clientes      │
├─────────────────┤
│ id (PK)         │─┐
│ nombre          │ │
│ telefono (UQ)   │ │
│ direccion       │ │
│ creado_en       │ │
└─────────────────┘ │
                    │
┌─────────────────┐ │
│  medicamentos   │ │
├─────────────────┤ │
│ id (PK)         │─┼─┐
│ codigo (UQ)     │ │ │
│ nombre          │ │ │
│ descripcion     │ │ │
│ precio          │ │ │
│ stock           │ │ │
└─────────────────┘ │ │
                    │ │
┌─────────────────┐ │ │
│    pedidos      │ │ │
├─────────────────┤ │ │
│ id (PK)         │─┼─┼─┐
│ cliente_id (FK) │◄┘ │ │
│ total           │   │ │
│ estado          │   │ │
│ creado_en       │   │ │
│ voucher_url     │   │ │
└─────────────────┘   │ │
                      │ │
┌─────────────────┐   │ │
│  pedido_items   │   │ │
├─────────────────┤   │ │
│ id (PK)         │   │ │
│ pedido_id (FK)  │◄──┘ │
│ medicamento_id  │◄────┘
│ cantidad        │
│ precio_unitario │
└─────────────────┘
                  ┌─────────────────┐
                  │     ventas      │
                  ├─────────────────┤
                  │ id (PK)         │
                  │ pedido_id (FK)  │◄──┐
                  │ monto           │   │
                  │ fecha           │   │
                  └─────────────────┘   │
                                        │
                       (referencia a pedidos)
```

## 🔄 Flujo de Datos

### 1. Pedido Nuevo
```
Móvil → n8n → PostgreSQL (cliente) → PostgreSQL (medicamentos)
  ↓
Proforma generada
  ↓
PayPal API
  ↓
Confirmación pago
  ↓
PostgreSQL (pedido + items + venta)
  ↓
Generar PDF/QR
  ↓
WhatsApp (Twilio)
```

### 2. Consulta de Ventas (Streamlit)
```
Streamlit → PostgreSQL (SELECT ventas + pedidos)
  ↓
Pandas DataFrame
  ↓
Matplotlib (gráficos)
  ↓
ReportLab (PDF)
  ↓
Usuario visualiza
```

## 🔧 Tecnologías Utilizadas

### Backend (n8n)
- **n8n**: Orquestación de workflows
- **PostgreSQL**: Base de datos relacional
- **PayPal API**: Procesamiento de pagos
- **Twilio API**: Envío de WhatsApp

### Frontend (Streamlit)
- **Streamlit**: Framework web Python
- **Pandas**: Análisis de datos
- **Matplotlib**: Visualización de gráficos
- **ReportLab**: Generación de PDF
- **qrcode**: Generación de códigos QR
- **SQLAlchemy**: ORM para PostgreSQL

## 📊 Variables de Entorno

### Archivo `.env`
```bash
# PostgreSQL
PG_HOST=vps.yamboly.lat
PG_PORT=2025
PG_USER=postgres
PG_PASSWORD=***
PG_DATABASE=farmacia_db

# n8n
N8N_WEBHOOK_URL=http://localhost:5678/webhook
N8N_ROUTE_ORDER=/webhook/order
N8N_ROUTE_PAYPAL_CONFIRM=/webhook/paypal_confirm

# PayPal
PAYPAL_CLIENT_ID=***
PAYPAL_CLIENT_SECRET=***
PAYPAL_ENV=sandbox

# Twilio
TWILIO_ACCOUNT_SID=***
TWILIO_AUTH_TOKEN=***
TWILIO_WHATSAPP_FROM=whatsapp:+1415***
```

## 🛡️ Seguridad

### Consideraciones Implementadas:
- ✅ Variables de entorno para credenciales
- ✅ `.gitignore` para excluir `.env`
- ✅ Uso de prepared statements (SQLAlchemy)
- ✅ Validación de stock antes de procesar

### Pendientes para Producción:
- ⚠️ HTTPS en todos los endpoints
- ⚠️ Autenticación JWT para API
- ⚠️ Rate limiting en webhooks
- ⚠️ Encriptación de datos sensibles
- ⚠️ Transacciones SERIALIZABLE para evitar race conditions

## 📈 Escalabilidad

### Recomendaciones:
1. **Cache**: Redis para consultas frecuentes
2. **Queue**: RabbitMQ/Celery para procesar pedidos async
3. **CDN**: Servir PDFs desde S3/CloudFlare
4. **Load Balancer**: Nginx para múltiples instancias de Streamlit
5. **Database**: Read replicas para reportes

## 🧪 Testing

### Niveles de prueba:
- **Unitario**: Funciones en `db.py` y `utils.py`
- **Integración**: Conexión PostgreSQL + generación PDF
- **E2E**: Flujo completo desde webhook hasta WhatsApp
- **Performance**: Carga con múltiples pedidos simultáneos

---

## 📞 Contacto y Soporte

Para más información, consulta:
- `README.md` - Documentación general
- `INICIO_RAPIDO.md` - Guía de inicio
- `n8n_workflow_example.md` - Configuración de n8n
- `n8n_snippets.md` - Snippets de código
