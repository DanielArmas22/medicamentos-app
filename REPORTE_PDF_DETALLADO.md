# 📊 Reporte PDF Detallado - Documentación

## 🎯 Características del Nuevo Reporte

El reporte PDF ahora incluye **múltiples páginas** con diseño profesional, gráficos estadísticos y detalles completos de todas las transacciones.

---

## 📄 Estructura del Reporte (3+ Páginas)

### **Página 1: Portada y Resumen Ejecutivo**

#### 🎨 Diseño Visual
- **Header degradado azul** (#667eea) con logo
- **Título principal**: "💊 Farmacia Digital"
- **Subtítulo**: "Reporte Detallado de Ventas"
- **Fecha de generación**: Formato completo con hora

#### 📊 Métricas Principales (Cajas destacadas)
```
┌─────────────────────────────────────────┐
│ 💰 Total de Ventas                      │
│    $X,XXX.XX (verde, tamaño 24)        │
│                                         │
│ 🛒 Transacciones                        │
│    XXX (azul, tamaño 24)               │
│                                         │
│ 📈 Ticket Promedio: $XX.XX             │
│ 📅 Período: Últimos X días             │
└─────────────────────────────────────────┘
```

#### 📈 Gráfico de Evolución
- **Gráfico de barras**: Ventas diarias
- **Colores**: Azul (#667eea) con transparencia
- **Eje X**: Fechas (formato dd/mm)
- **Eje Y**: Montos en dólares
- **Resolución**: 500x180 pixels
- **Grid**: Líneas horizontales para facilitar lectura

---

### **Página 2: Análisis de Productos**

#### 🏆 Top 5 Medicamentos Más Vendidos

**Gráfico de barras horizontales**:
- Color verde (#28a745) corporativo
- Ordenado de mayor a menor venta
- Muestra total de ventas por medicamento
- Grid vertical para precisión

**Información mostrada**:
- Nombre del medicamento
- Total vendido en dólares
- Ordenamiento descendente

---

### **Página 3+: Detalle Completo de Pedidos**

#### 📋 Tabla Detallada con Headers Profesionales

**Columnas de la tabla**:
1. **ID** - Número de pedido (#1, #2, etc.)
2. **Fecha** - Formato: dd/mm/yyyy HH:MM
3. **Cliente** - Nombre o teléfono (máx 20 chars)
4. **Método** - Método de pago (PAYPAL, EFECTIVO, etc.)
5. **Total** - Monto en dólares (negrita)

**Características**:
- ✅ **Headers con fondo azul** (#667eea)
- ✅ **Filas alternadas** (gris claro #f8f9fa)
- ✅ **Paginación automática** cuando se llena la página
- ✅ **Headers repetidos** en cada nueva página
- ✅ **Footer** en cada página con número y fecha

---

## 🎨 Elementos de Diseño

### Paleta de Colores
```python
# Colores corporativos
AZUL_PRIMARY = '#667eea'      # Headers y highlights
VERDE_SUCCESS = '#28a745'     # Ventas/éxito
AZUL_INFO = '#007bff'         # Información
GRIS_BACKGROUND = '#f8f9fa'   # Fondos alternados
GRIS_TEXT = '#666666'         # Textos secundarios
```

### Tipografías
```python
# Fuentes y tamaños
Título Principal:  Helvetica-Bold, 28pt
Subtítulo:         Helvetica-Bold, 16pt
Headers:           Helvetica-Bold, 14pt
Métricas grandes:  Helvetica-Bold, 24pt
Texto normal:      Helvetica, 10-12pt
Texto pequeño:     Helvetica, 9pt
Footer:            Helvetica-Oblique, 8pt
```

---

## 📊 Gráficos Incluidos

### Gráfico 1: Ventas Diarias (Barras)
- **Ubicación**: Página 1
- **Tamaño**: 500x180 pixels
- **Tipo**: Barras verticales
- **Datos**: Suma de ventas por día
- **Archivo temporal**: `temp_grafico1.png`

```python
# Características técnicas
- Formato: PNG con transparencia
- DPI: 100
- Backend: matplotlib 'Agg' (sin GUI)
- Autolimpieza: Archivo eliminado después de incluir en PDF
```

### Gráfico 2: Top Medicamentos (Barras Horizontales)
- **Ubicación**: Página 2
- **Tamaño**: 500x180 pixels
- **Tipo**: Barras horizontales
- **Datos**: Top 5 productos más vendidos
- **Archivo temporal**: `temp_grafico2.png`

```python
# Características técnicas
- Usa función: get_medicamentos_top(5)
- Muestra: Nombre y total de ventas
- Color: Verde corporativo (#28a745)
- Grid: Eje horizontal para facilitar lectura
```

---

## 🔧 Funcionalidades Técnicas

### Paginación Automática
```python
if y_pos < 80:  # Espacio mínimo en página
    # Dibujar footer de página actual
    c.setFont("Helvetica-Oblique", 8)
    c.drawCentredString(width/2, 40, f"Página {c.getPageNumber()} | ...")
    
    # Crear nueva página
    c.showPage()
    
    # Re-dibujar header y continuar
```

### Limpieza de Archivos Temporales
```python
# Al finalizar
for temp_file in temp_graficos:
    try:
        if os.path.exists(temp_file):
            os.remove(temp_file)
    except:
        pass
```

### Descarga Directa desde Streamlit
```python
st.download_button(
    label="⬇️ Descargar Reporte PDF",
    data=buffer,
    file_name=f'reporte_ventas_{timestamp}.pdf',
    mime="application/pdf",
    use_container_width=True
)
```

---

## 📦 Ejemplo de Uso

```python
# En Streamlit UI
if st.button('📊 Generar Reporte Completo PDF'):
    # 1. Prepara datos de ventas completadas
    # 2. Genera gráficos (matplotlib)
    # 3. Crea PDF multi-página (reportlab)
    # 4. Ofrece descarga directa
    # 5. Limpia archivos temporales
```

---

## 🎯 Casos de Uso

### Reportes Diarios
- Resumen de ventas del día
- Comparativa con días anteriores
- Identificación de tendencias

### Análisis Mensual
- Total de ventas del mes
- Productos más vendidos
- Clientes más frecuentes

### Auditoría
- Registro completo de transacciones
- Información detallada por pedido
- Trazabilidad de pagos

---

## 🚀 Mejoras Futuras Sugeridas

### Gráficos Adicionales
- [ ] Gráfico de pastel (distribución de métodos de pago)
- [ ] Gráfico de líneas (tendencia semanal)
- [ ] Mapa de calor (ventas por hora del día)

### Filtros Personalizados
- [ ] Rango de fechas seleccionable
- [ ] Filtro por cliente específico
- [ ] Filtro por categoría de medicamento
- [ ] Filtro por método de pago

### Estadísticas Avanzadas
- [ ] Comparativa con período anterior
- [ ] Proyección de ventas futuras
- [ ] Análisis de margen de ganancia
- [ ] Tasa de conversión de clientes

### Exportación
- [ ] Exportar también en Excel (.xlsx)
- [ ] Envío automático por email
- [ ] Programación de reportes automáticos
- [ ] Integración con n8n para distribución

---

## 📝 Código de Referencia

### Estructura Básica del PDF
```python
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

buffer = io.BytesIO()
c = canvas.Canvas(buffer, pagesize=letter)
width, height = letter

# Dibujar elementos
c.setFillColor(colors.HexColor('#667eea'))
c.rect(x, y, width, height, fill=True)
c.setFont("Helvetica-Bold", 14)
c.drawString(x, y, "Texto")

# Nueva página
c.showPage()

# Guardar
c.save()
buffer.seek(0)
```

### Integración con Matplotlib
```python
import matplotlib
matplotlib.use('Agg')  # Backend sin GUI
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6, 3))
ax.bar(x, y, color='#667eea')
plt.savefig('temp.png', dpi=100, bbox_inches='tight')
plt.close()

# Incluir en PDF
c.drawImage('temp.png', x, y, width=500, height=180)
```

---

## 📊 Métricas del Reporte

| Métrica | Valor Típico |
|---------|-------------|
| Páginas generadas | 3-10 (depende de datos) |
| Tiempo de generación | 2-5 segundos |
| Tamaño de archivo | 100-500 KB |
| Gráficos incluidos | 2 (ampliable) |
| Registros por página | ~35 pedidos |

---

## 🔗 Dependencias

```python
# Reportlab
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

# Matplotlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Pandas (para manipulación de datos)
import pandas as pd
```

---

## 📅 Última Actualización

**16 de octubre de 2025**

---

**💡 Tip**: El reporte se genera con timestamp único para evitar sobrescribir reportes anteriores:
```
reporte_ventas_detallado_20251016_220530.pdf
```

---

**Desarrollado con ❤️ para Farmacia Digital**
