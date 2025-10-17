# Medicamentos App 💊

> Sistema completo de pedidos de medicamentos con agentes inteligentes (n8n), pagos automatizados (PayPal) y dashboard de análisis (Streamlit)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)](https://streamlit.io/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13+-blue.svg)](https://www.postgresql.org/)
[![n8n](https://img.shields.io/badge/n8n-Workflow-orange.svg)](https://n8n.io/)

---

## 🚀 Inicio Rápido

```cmd
# 1. Instalar dependencias
install.bat

# 2. Crear tablas en PostgreSQL
python setup_database.py

# 3. Ejecutar aplicación
run.bat
```

**📖 Documentación completa:** [INICIO_RAPIDO.md](INICIO_RAPIDO.md)

---

## 🎯 Características

- ✅ Webhooks en n8n para recibir pedidos desde dispositivos móviles
- ✅ Registro automático de clientes nuevos en PostgreSQL (con dirección)
- ✅ Verificación de disponibilidad en tabla `medicamentos`
- ✅ Generación de proforma con monto total
- ✅ Integración de pago con PayPal (Sandbox)
- ✅ Registro de pedido y actualización automática de stock
- ✅ Generación de voucher con código QR
- ✅ Envío de voucher por WhatsApp (Twilio API)
- ✅ Dashboard Streamlit para visualizar ventas
- ✅ Generación de reportes PDF con gráficos

## 📁 Estructura del Proyecto

```
medicamentos-app/
├── 📄 app.py                      # Aplicación Streamlit principal
├── 📄 db.py                       # Conexión y queries PostgreSQL
├── 📄 utils.py                    # Utilidades (PDF, QR)
├── 📄 test_connection.py          # Script de prueba de conexión
├── 📄 setup_database.py           # Script para crear tablas (Python)
├── 📄 requirements.txt            # Dependencias Python
├── 📄 .env                        # Variables de entorno (NO subir a git)
├── 📄 .env.example               # Plantilla de variables
├── 📄 .gitignore                 # Archivos a ignorar en git
├── 📜 README.md                  # Este archivo
├── 📜 INICIO_RAPIDO.md           # Guía de inicio rápido
├── 📜 ARQUITECTURA.md            # Documentación de arquitectura
├── 🪟 install.bat                # Script de instalación (Windows)
├── 🪟 run.bat                    # Script para ejecutar app (Windows)
├── 🪟 setup_db.bat               # Script para crear DB con psql
├── 📂 sql/
│   ├── schema.sql               # Esquema de base de datos
│   └── seed_data.sql            # Datos de prueba
├── 📜 n8n_workflow_example.md   # Guía del workflow n8n
└── 📜 n8n_snippets.md           # Snippets y ejemplos de nodos

```

## 📚 Documentación

- 📖 **[RESUMEN_PROYECTO.md](RESUMEN_PROYECTO.md)** - Resumen completo de todo lo creado
- 🚀 **[INICIO_RAPIDO.md](INICIO_RAPIDO.md)** - Instrucciones paso a paso para ejecutar en 3 minutos
- 🏗️ **[ARQUITECTURA.md](ARQUITECTURA.md)** - Diagramas y explicación técnica del sistema
- 📱 **[CASO_DE_USO.md](CASO_DE_USO.md)** - Ejemplo completo con personaje y flujo real
- ❓ **[FAQ.md](FAQ.md)** - Preguntas frecuentes y solución de problemas
- 🔄 **[n8n_workflow_example.md](n8n_workflow_example.md)** - Guía completa para configurar n8n
- 💻 **[n8n_snippets.md](n8n_snippets.md)** - Código y ejemplos de nodos específicos

## 🚀 Instalación y Configuración

### Requisitos Previos
- Python 3.8 o superior
- PostgreSQL instalado o acceso remoto
- (Opcional) n8n instalado para el workflow completo

### Paso 1: Clonar o descargar el proyecto

```cmd
cd "d:\SISTEMAS\CICLO VIII\INGENIERIA DE SOFTWARE II\S07\medicamentos-app"
```

### Paso 2: Instalar dependencias Python

```cmd
pip install -r requirements.txt
```

### Paso 3: Configurar variables de entorno

El archivo `.env` ya está configurado con las credenciales de PostgreSQL. 
Verifica y ajusta si es necesario:

```
PG_HOST=vps.yamboly.lat
PG_PORT=2025
PG_USER=postgres
PG_PASSWORD=6dfd104bfef51aecea8a
PG_DATABASE=farmacia_db
```

### Paso 4: Crear el esquema de base de datos

Conecta a tu PostgreSQL y ejecuta los scripts:

```cmd
psql -h vps.yamboly.lat -p 2025 -U postgres -d farmacia_db -f sql\schema.sql
psql -h vps.yamboly.lat -p 2025 -U postgres -d farmacia_db -f sql\seed_data.sql
```

**Alternativa con pgAdmin o DBeaver:**
- Abre el archivo `sql/schema.sql` y ejecútalo
- Luego ejecuta `sql/seed_data.sql` para insertar medicamentos de prueba

### Paso 5: Probar la conexión

```cmd
python test_connection.py
```

Deberías ver un mensaje de conexión exitosa y las tablas creadas.

### Paso 6: Ejecutar la aplicación Streamlit

```cmd
streamlit run app.py
```

La aplicación se abrirá en tu navegador en `http://localhost:8501`

## 🎮 Uso de la Aplicación

### Dashboard Principal
1. **Inventario**: Visualiza todos los medicamentos disponibles con stock
2. **Simular Pedido**: Usa el sidebar para crear un pedido de prueba
3. **Gráficos de Ventas**: Ve las ventas realizadas por fecha
4. **Generar Reporte PDF**: Crea un reporte completo de ventas

### Simular un Pedido (sin n8n)

En el sidebar, ingresa:
- **Nombre**: Nombre del cliente
- **Teléfono**: Número único (ej: +51912345678)
- **Dirección**: Dirección de entrega
- **Códigos y cantidades**: JSON con formato:
  ```json
  [{"codigo":"MED-001","cantidad":2}, {"codigo":"MED-002","cantidad":1}]
  ```

Click en "Enviar pedido" para:
1. Registrar/buscar cliente
2. Verificar stock
3. Calcular total
4. Confirmar pago (simulado)
5. Generar voucher PDF con QR
6. Actualizar stock
7. Registrar venta

## 🔧 Integración con n8n

Ver archivos:
- `n8n_workflow_example.md` - Guía completa del flujo
- `n8n_snippets.md` - Snippets de nodos específicos

### Variables de entorno en n8n:
```
N8N_WEBHOOK_URL=http://localhost:5678/webhook
N8N_ROUTE_ORDER=/webhook/order
N8N_ROUTE_PAYPAL_CONFIRM=/webhook/paypal_confirm
```

## 📊 Base de Datos

### Tablas principales:
- `clientes` - Información de clientes
- `medicamentos` - Catálogo de productos
- `pedidos` - Órdenes realizadas
- `pedido_items` - Detalle de items por pedido
- `ventas` - Registro de ventas confirmadas

## 🔐 Seguridad

⚠️ **IMPORTANTE**: 
- No subas el archivo `.env` a git (ya está en `.gitignore`)
- Usa credenciales de sandbox para PayPal en desarrollo
- Configura HTTPS en producción
- Valida y sanitiza todas las entradas de usuario

## 📝 Notas Adicionales

- **Stock**: Se actualiza automáticamente al confirmar pedido
- **Vouchers**: Se guardan en la raíz del proyecto como `voucher_pedido_X.pdf`
- **Reportes**: Se generan como `reporte_ventas.pdf`
- **QR Codes**: Contienen información del pedido (id y monto)

## 🐛 Troubleshooting

### Error de conexión a PostgreSQL
```cmd
python test_connection.py
```
Verifica host, puerto y credenciales en `.env`

### Error "Module not found"
```cmd
pip install -r requirements.txt
```

### Puerto 8501 ocupado
```cmd
streamlit run app.py --server.port 8502
```

## 📞 Soporte

Para más información sobre el workflow de n8n, consulta la documentación en:
- `n8n_workflow_example.md`
- `n8n_snippets.md`
