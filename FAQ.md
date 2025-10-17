# ❓ Preguntas Frecuentes (FAQ)

## 📋 Instalación y Configuración

### ¿Qué necesito para ejecutar esta aplicación?
- Python 3.8 o superior
- Acceso a una base de datos PostgreSQL (local o remota)
- (Opcional) n8n instalado para el workflow completo
- (Opcional) Credenciales de PayPal Sandbox
- (Opcional) Credenciales de Twilio para WhatsApp

### ¿Puedo usar esta app sin n8n?
Sí, la aplicación Streamlit funciona de forma independiente. El workflow de n8n es opcional y sirve para automatizar el proceso completo desde dispositivos móviles.

### ¿Necesito instalar PostgreSQL en mi máquina?
No necesariamente. El archivo `.env` ya está configurado para conectarse a un servidor PostgreSQL remoto (`vps.yamboly.lat:2025`). Si quieres usar una base de datos local, puedes cambiar las variables en `.env`.

---

## 🔧 Problemas Comunes

### Error: "No module named 'streamlit'"
**Solución:**
```cmd
pip install -r requirements.txt
```
O ejecuta:
```cmd
install.bat
```

### Error: "connection refused" al conectar a PostgreSQL
**Causas posibles:**
1. El servidor PostgreSQL no está ejecutándose
2. El firewall bloquea el puerto 2025
3. Las credenciales en `.env` son incorrectas

**Solución:**
```cmd
python test_connection.py
```
Verifica el mensaje de error específico.

### Error: "relation 'medicamentos' does not exist"
**Causa:** Las tablas no han sido creadas.

**Solución:**
```cmd
python setup_database.py
```

### Error: "psycopg2 not found"
**Solución:**
```cmd
pip install psycopg2-binary
```

### Error: "Port 8501 is already in use"
**Solución:** Ejecuta Streamlit en otro puerto:
```cmd
streamlit run app.py --server.port 8502
```

---

## 💳 PayPal

### ¿Cómo obtengo las credenciales de PayPal Sandbox?
1. Ve a https://developer.paypal.com/
2. Inicia sesión (o crea una cuenta)
3. Ve a "Apps & Credentials"
4. Selecciona "Sandbox"
5. Crea una nueva app
6. Copia el `Client ID` y `Client Secret`
7. Pégalos en el archivo `.env`

### ¿Puedo usar PayPal en producción?
Sí, pero debes:
1. Cambiar `PAYPAL_ENV=sandbox` a `PAYPAL_ENV=live`
2. Usar credenciales de producción (no sandbox)
3. Completar la verificación de PayPal para tu cuenta de negocio

---

## 📱 WhatsApp / Twilio

### ¿Cómo envío mensajes por WhatsApp?
Necesitas una cuenta de Twilio con WhatsApp habilitado:
1. Ve a https://www.twilio.com/
2. Crea una cuenta
3. Activa WhatsApp en tu cuenta
4. Obtén tu `Account SID` y `Auth Token`
5. Configura un número WhatsApp sender
6. Actualiza las variables en `.env`

### ¿Hay alternativas a Twilio?
Sí, puedes usar:
- WhatsApp Business API directamente
- 360dialog
- MessageBird
- Vonage (Nexmo)

Deberás adaptar el código en el workflow de n8n.

---

## 🗄️ Base de Datos

### ¿Puedo usar MySQL en lugar de PostgreSQL?
Sí, pero deberás:
1. Modificar `db.py` para usar el conector MySQL
2. Ajustar el SQL en `sql/schema.sql` (sintaxis MySQL)
3. Cambiar la URL de conexión en SQLAlchemy

### ¿Cómo hago backup de la base de datos?
```cmd
pg_dump -h vps.yamboly.lat -p 2025 -U postgres -d farmacia_db > backup.sql
```

### ¿Cómo restauro un backup?
```cmd
psql -h vps.yamboly.lat -p 2025 -U postgres -d farmacia_db < backup.sql
```

---

## 📊 Streamlit

### ¿Cómo despliego la app en producción?
Opciones recomendadas:
1. **Streamlit Cloud** (gratis): https://streamlit.io/cloud
2. **Heroku**: Con buildpack de Python
3. **Docker**: Usa el Dockerfile incluido (si lo creas)
4. **VPS propio**: Con Nginx como reverse proxy

### ¿Puedo cambiar el puerto de Streamlit?
Sí, edita `.env`:
```
STREAMLIT_PORT=8080
```

O ejecuta directamente:
```cmd
streamlit run app.py --server.port 8080
```

### ¿Cómo protejo la app con contraseña?
Streamlit no tiene autenticación nativa. Opciones:
1. Usa `streamlit-authenticator` (librería)
2. Despliega detrás de Nginx con auth básico
3. Usa un servicio como Auth0

---

## 🔐 Seguridad

### ¿Es seguro subir este código a GitHub?
Sí, SIEMPRE QUE:
- ✅ **NO** subas el archivo `.env`
- ✅ El `.gitignore` esté configurado correctamente
- ✅ No escribas credenciales en el código

### ¿Cómo protejo las credenciales?
1. Usa variables de entorno (`.env`)
2. En producción, usa servicios como:
   - AWS Secrets Manager
   - HashiCorp Vault
   - Azure Key Vault

### ¿Qué hago si subí credenciales por error?
1. Revoca inmediatamente las credenciales en PayPal/Twilio
2. Cambia la contraseña de PostgreSQL
3. Genera nuevas credenciales
4. Usa `git filter-branch` o BFG Repo-Cleaner para limpiar el historial

---

## 🚀 n8n

### ¿Dónde descargo n8n?
- **Cloud** (recomendado): https://n8n.io/cloud
- **Self-hosted**: 
  ```cmd
  npm install -g n8n
  n8n start
  ```
- **Docker**:
  ```cmd
  docker run -it --rm -p 5678:5678 n8nio/n8n
  ```

### ¿Cómo importo el workflow a n8n?
Actualmente se provee documentación y snippets. Para un workflow completo JSON:
1. Crea los nodos manualmente siguiendo `n8n_workflow_example.md`
2. O solicita el archivo JSON exportado

### ¿Puedo usar otra herramienta en lugar de n8n?
Sí, alternativas:
- Zapier
- Make (Integromat)
- Apache Airflow
- Prefect

---

## 📈 Rendimiento

### ¿Cuántos pedidos puede manejar?
Depende de tu infraestructura:
- **PostgreSQL**: Miles de inserts/segundo
- **Streamlit**: ~100 usuarios concurrentes (single instance)
- **n8n**: Cientos de workflows/minuto

Para más escala:
- Usa un pool de conexiones en PostgreSQL
- Despliega múltiples instancias de Streamlit con load balancer
- Usa n8n en modo queue

### ¿Cómo optimizo las consultas?
1. Crea índices en columnas frecuentemente consultadas:
   ```sql
   CREATE INDEX idx_clientes_telefono ON clientes(telefono);
   CREATE INDEX idx_medicamentos_codigo ON medicamentos(codigo);
   ```
2. Usa `EXPLAIN ANALYZE` para ver planes de ejecución
3. Considera caching con Redis

---

## 🎨 Personalización

### ¿Cómo cambio los colores de Streamlit?
Crea un archivo `.streamlit/config.toml`:
```toml
[theme]
primaryColor="#FF4B4B"
backgroundColor="#FFFFFF"
secondaryBackgroundColor="#F0F2F6"
textColor="#262730"
font="sans serif"
```

### ¿Puedo agregar más campos a los clientes?
Sí:
1. Modifica `sql/schema.sql`:
   ```sql
   ALTER TABLE clientes ADD COLUMN email VARCHAR(255);
   ```
2. Actualiza las funciones en `db.py`
3. Modifica el formulario en `app.py`

---

## 🆘 Soporte

### ¿Dónde encuentro más ayuda?
- **Documentación completa**: `README.md`
- **Guía de inicio**: `INICIO_RAPIDO.md`
- **Arquitectura**: `ARQUITECTURA.md`
- **n8n**: `n8n_workflow_example.md`

### ¿Cómo reporto un bug?
Crea un issue en GitHub con:
1. Descripción del problema
2. Pasos para reproducir
3. Mensaje de error completo
4. Versión de Python y SO

### ¿Puedo contribuir al proyecto?
¡Sí! Pull requests son bienvenidos. Áreas de mejora:
- Tests unitarios
- Mejoras de UI
- Optimizaciones de rendimiento
- Documentación adicional
