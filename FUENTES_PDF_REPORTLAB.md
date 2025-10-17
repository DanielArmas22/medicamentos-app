# 📝 Fuentes Válidas para ReportLab PDF

## 🎨 Fuentes Estándar Disponibles

ReportLab viene con 14 fuentes estándar de Type 1 que están siempre disponibles:

### **Helvetica** (Sans-serif)
```python
c.setFont("Helvetica", 12)              # Normal
c.setFont("Helvetica-Bold", 12)         # Negrita
c.setFont("Helvetica-Oblique", 12)      # Cursiva ⚠️ NO "Helvetica-Italic"
c.setFont("Helvetica-BoldOblique", 12)  # Negrita Cursiva
```

### **Times** (Serif)
```python
c.setFont("Times-Roman", 12)            # Normal
c.setFont("Times-Bold", 12)             # Negrita
c.setFont("Times-Italic", 12)           # Cursiva ✅ Sí usa "Italic"
c.setFont("Times-BoldItalic", 12)       # Negrita Cursiva
```

### **Courier** (Monoespaciada)
```python
c.setFont("Courier", 12)                # Normal
c.setFont("Courier-Bold", 12)           # Negrita
c.setFont("Courier-Oblique", 12)        # Cursiva ⚠️ NO "Courier-Italic"
c.setFont("Courier-BoldOblique", 12)    # Negrita Cursiva
```

### **Symbol y ZapfDingbats** (Símbolos)
```python
c.setFont("Symbol", 12)                 # Símbolos matemáticos
c.setFont("ZapfDingbats", 12)          # Símbolos decorativos
```

---

## ⚠️ Errores Comunes

### ❌ **INCORRECTO**
```python
c.setFont("Helvetica-Italic", 12)      # KeyError!
c.setFont("Courier-Italic", 12)        # KeyError!
c.setFont("Arial", 12)                 # No existe en estándar
c.setFont("Calibri", 12)               # No existe en estándar
```

### ✅ **CORRECTO**
```python
c.setFont("Helvetica-Oblique", 12)     # Cursiva de Helvetica
c.setFont("Courier-Oblique", 12)       # Cursiva de Courier
c.setFont("Times-Italic", 12)          # Cursiva de Times (único que usa Italic)
```

---

## 🔍 Regla Mnemotécnica

> **Times usa "Italic", todos los demás usan "Oblique"**

- **Times**: `Times-Italic`, `Times-BoldItalic`
- **Helvetica**: `Helvetica-Oblique`, `Helvetica-BoldOblique`
- **Courier**: `Courier-Oblique`, `Courier-BoldOblique`

---

## 💡 Usar Fuentes Personalizadas

Si necesitas fuentes como Arial, Calibri u otras:

```python
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Registrar fuente TrueType
pdfmetrics.registerFont(TTFont('Arial', 'Arial.ttf'))

# Usar la fuente
c.setFont("Arial", 12)
```

**Nota**: Necesitas tener el archivo `.ttf` de la fuente.

---

## 📊 Ejemplo Completo de Uso

```python
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

def generar_pdf_ejemplo():
    c = canvas.Canvas("ejemplo.pdf", pagesize=letter)
    width, height = letter
    
    # Título - Helvetica Negrita
    c.setFont("Helvetica-Bold", 24)
    c.drawString(50, height-50, "Título del Documento")
    
    # Subtítulo - Helvetica Normal
    c.setFont("Helvetica", 14)
    c.drawString(50, height-80, "Subtítulo informativo")
    
    # Contenido - Times Roman
    c.setFont("Times-Roman", 12)
    c.drawString(50, height-120, "Este es el contenido principal del documento.")
    
    # Énfasis - Times Italic (no Oblique!)
    c.setFont("Times-Italic", 12)
    c.drawString(50, height-140, "Texto en cursiva con Times.")
    
    # Énfasis - Helvetica Oblique
    c.setFont("Helvetica-Oblique", 12)
    c.drawString(50, height-160, "Texto en cursiva con Helvetica.")
    
    # Código - Courier
    c.setFont("Courier", 10)
    c.drawString(50, height-200, "codigo_ejemplo = 'Monoespaciado'")
    
    # Footer - Helvetica Oblique pequeña
    c.setFont("Helvetica-Oblique", 8)
    c.drawCentredString(width/2, 30, "Generado con ReportLab")
    
    c.save()
```

---

## 🛠️ Corrección Aplicada en el Proyecto

### Antes (❌ Error):
```python
c.setFont("Helvetica-Italic", 8)  # KeyError!
c.drawCentredString(width/2, 30, f"Generado el {fecha}")
```

### Después (✅ Correcto):
```python
c.setFont("Helvetica-Oblique", 8)  # Funciona!
c.drawCentredString(width/2, 30, f"Generado el {fecha}")
```

---

## 📚 Referencia Rápida

| Fuente Base | Normal | Negrita | Cursiva | Negrita+Cursiva |
|-------------|--------|---------|---------|-----------------|
| **Helvetica** | `Helvetica` | `Helvetica-Bold` | `Helvetica-Oblique` | `Helvetica-BoldOblique` |
| **Times** | `Times-Roman` | `Times-Bold` | `Times-Italic` | `Times-BoldItalic` |
| **Courier** | `Courier` | `Courier-Bold` | `Courier-Oblique` | `Courier-BoldOblique` |

---

## 🔗 Documentación Oficial

- [ReportLab User Guide - Fonts](https://www.reportlab.com/docs/reportlab-userguide.pdf)
- [PDF Reference - Standard Type 1 Fonts](https://www.adobe.com/content/dam/acom/en/devnet/pdf/pdfs/PDF32000_2008.pdf)

---

## 📅 Última Actualización

**16 de octubre de 2025**

---

**Tip**: Si no estás seguro del nombre de una fuente, usa `Helvetica` (normal) que siempre funciona. 😉
