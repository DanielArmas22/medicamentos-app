# 🚀 Inicio Rápido - Medicamentos App

## Instrucciones para Windows (3 pasos)

### 📋 Paso 1: Instalar dependencias

Ejecuta el archivo batch de instalación:

```cmd
install.bat
```

Este script automáticamente:
- Verifica Python
- Instala todas las dependencias de `requirements.txt`
- Prueba la conexión a PostgreSQL

**Alternativa manual:**
```cmd
pip install -r requirements.txt
```

### 🗄️ Paso 2: Crear tablas en PostgreSQL

**Opción A - Usando Python (RECOMENDADO):**
```cmd
python setup_database.py
```

**Opción B - Usando psql (si lo tienes instalado):**
```cmd
setup_db.bat
```

**Opción C - Manual con pgAdmin/DBeaver:**
1. Abre pgAdmin o DBeaver
2. Conecta a: `vps.yamboly.lat:2025`
3. Base de datos: `farmacia_db`
4. Ejecuta el contenido de `sql/schema.sql`
5. Ejecuta el contenido de `sql/seed_data.sql`

### ▶️ Paso 3: Ejecutar la aplicación

```cmd
run.bat
```

O manualmente:
```cmd
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en:
**http://localhost:8501**

---

## 🧪 Probar la aplicación

### 1. Ver el inventario
En la pantalla principal verás los medicamentos disponibles:
- Paracetamol 500mg (100 unidades)
- Ibuprofeno 400mg (50 unidades)
- Amoxicilina 500mg (25 unidades)

### 2. Crear un pedido de prueba

En el **sidebar izquierdo**, ingresa:

**Nombre:** Juan Pérez  
**Teléfono:** +51912345678  
**Dirección:** Av. Siempre Viva 123  

**Códigos y cantidades (JSON):**
```json
[{"codigo":"MED-001","cantidad":2}, {"codigo":"MED-002","cantidad":1}]
```

Click en **"Enviar pedido (simular webhook n8n)"**

### 3. Confirmar el pago

Después de ver la proforma con el total, click en:
**"Confirmar y pagar (simular PayPal)"**

Esto generará:
- ✅ Registro del pedido en BD
- ✅ Actualización del stock
- ✅ Voucher PDF con código QR (guardado en la raíz)
- ✅ Registro de la venta

### 4. Ver estadísticas

- **Gráficos de ventas**: Se mostrarán automáticamente debajo
- **Generar reporte PDF**: Click en el botón para crear un reporte completo

---

## 📊 Verificar datos en PostgreSQL

Para verificar que todo se guardó correctamente:

```sql
-- Ver clientes registrados
SELECT * FROM clientes;

-- Ver pedidos
SELECT * FROM pedidos;

-- Ver ventas
SELECT * FROM ventas;

-- Ver stock actualizado
SELECT codigo, nombre, stock FROM medicamentos;
```

---

## 🔧 Troubleshooting

### Error: "Module not found"
```cmd
pip install -r requirements.txt
```

### Error: "Connection refused" o timeout
Verifica que el firewall permita conexiones al puerto 2025:
```cmd
python test_connection.py
```

### Error: "Table does not exist"
Ejecuta nuevamente:
```cmd
python setup_database.py
```

### Puerto 8501 ya está en uso
```cmd
streamlit run app.py --server.port 8502
```

---

## 📁 Archivos generados

Durante el uso, se crearán:
- `voucher_pedido_X.pdf` - Vouchers de cada pedido
- `reporte_ventas.pdf` - Reportes generados
- `qr.png` (temporal) - Códigos QR generados

---

## 🎯 Próximos pasos

1. ✅ **Aplicación funcionando localmente**
2. 🔄 **Configurar n8n** (ver `n8n_workflow_example.md`)
3. 💳 **Integrar PayPal real** (credenciales sandbox en `.env`)
4. 📱 **Configurar Twilio** para WhatsApp
5. 🚀 **Deploy a producción**

---

## 💡 Consejos

- **Datos de prueba**: Los 3 medicamentos ya están insertados con `seed_data.sql`
- **Cliente nuevo**: Cada teléfono único crea un cliente nuevo
- **Stock**: Se actualiza automáticamente al confirmar pedido
- **PDF con QR**: El código QR contiene el ID del pedido y monto

¿Necesitas ayuda? Revisa el `README.md` principal para más detalles.
