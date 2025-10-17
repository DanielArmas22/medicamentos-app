Guía para crear el workflow en n8n

Resumen del flujo:
1. Webhook HTTP (POST) expuesto por n8n: recibe el pedido desde el dispositivo móvil.
2. Nodo SQL (Postgres): busca cliente por teléfono; si no existe, crea cliente.
3. Nodo SQL: verifica existencia y stock en `medicamentos` para los códigos y cantidades proporcionadas.
4. Nodo HTTP / Set: genera proforma y envía respuesta al móvil con detalles y monto.
5. Nodo PayPal (HTTP Request): crear orden en PayPal (sandbox) y devolver link de pago.
6. Nodo Webhook (listener) para confirmar pago o IPN: al confirmar, crear `pedido`, insertar `pedido_items`, actualizar stock, registrar `venta`.
7. Nodo HTTP/Request a servicio de generación de PDF o usar función JS para generar voucher con QR.
8. Nodo Twilio (o HTTP) para enviar el voucher por WhatsApp al número del cliente.

Variables de entorno en n8n (ConfigMaps / .env):
- N8N_WEBHOOK_BASE_URL -> `N8N_BASE_URL` (ej: https://mi-n8n.example.com)
- PG_HOST, PG_PORT, PG_USER, PG_PASSWORD, PG_DATABASE
- PAYPAL_CLIENT_ID, PAYPAL_CLIENT_SECRET
- TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_FROM

Ejemplo de payload entrante (POST al webhook de n8n):
{
  "nombre": "Juan Perez",
  "telefono": "+51912345678",
  "direccion": "Av. Siempre Viva 123",
  "items": [
    {"codigo": "MED-001", "cantidad": 2},
    {"codigo": "MED-010", "cantidad": 1}
  ]
}

Notas:
- En n8n, usa el nodo Postgres para ejecutar SQL parametrizado y evitar inyecciones.
- Para PayPal usa la API REST: https://developer.paypal.com/docs/api/overview/ (crear orden y capturar pago).
- Para enviar por WhatsApp se recomienda Twilio API for WhatsApp (o el proveedor local que prefieras).
- Si prefieres no usar Twilio, puedes enviar un link al PDF por email usando SendGrid o similar.

