Snippets y ejemplo para importar en n8n (simplificado)

1) Webhook node (HTTP POST)
- Path: /order (o usar `N8N_ROUTE_ORDER`)
- Response Mode: On Received

Payload esperado:
{
  "nombre": "Juan Perez",
  "telefono": "+51912345678",
  "direccion": "Av. Siempre Viva 123",
  "items": [
    {"codigo": "MED-001", "cantidad": 2}
  ]
}

2) Node: Postgres (Buscar cliente)
Query: SELECT * FROM clientes WHERE telefono = {{ $json["telefono"] }}

3) Node: IF (cliente existe)
- Si no existe: Node Postgres INSERT INTO clientes (nombre, telefono, direccion) VALUES (...) RETURNING *

4) Node: Postgres - verificar medicamentos
Query: SELECT * FROM medicamentos WHERE codigo = ANY({{ $json["items"].map(i => `'${i.codigo}'`) }})

5) Node: Function/Set - crear proforma (calcula total)
- iterar sobre items, buscar match en resultados de medicamentos y sumar precio * cantidad

6) Node: HTTP Request (PayPal) - crear orden de pago (REST)
- URL: https://api-m.sandbox.paypal.com/v2/checkout/orders
- Auth: Bearer (obtener token con client_id/secret)
- Body: purchase_units con amount

7) Node: Webhook (ruta `N8N_ROUTE_PAYPAL_CONFIRM`) para recibir confirmación de pago y ejecutar:
- Insert en pedidos, insertar pedido_items, actualizar stock
- Generar PDF (podría llamarse a microservicio o usar un node Function para generar base64)
- Enviar WhatsApp con Twilio (archivo o link al PDF)

Ejemplo SQL para crear pedido (parcial):
-- Suponiendo que ya tienes cliente_id y items con medicamento_id
INSERT INTO pedidos (cliente_id, total, estado) VALUES ({{ $json["cliente_id"] }}, {{ $json["total"] }}, 'enviado') RETURNING id;

-- Insert items y actualizar stock en nodos separados


Notas finales:
- Reemplaza la lógica JS por nodos cuando sea posible para auditar mejor cada paso en n8n.
- Asegura que las credenciales estén en las credenciales de n8n (Postgres, Twilio, PayPal).
