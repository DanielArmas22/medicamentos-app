import os
import io
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import qrcode
from PIL import Image


def generar_voucher_pdf(pedido, cliente, items, total):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 50, f"Voucher de venta - Pedido {pedido['id']}")
    c.drawString(50, height - 70, f"Cliente: {cliente['nombre']} - Tel: {cliente['telefono']}")
    c.drawString(50, height - 90, f"Direccion: {cliente['direccion']}")

    y = height - 130
    for it in items:
        c.drawString(50, y, f"{it['nombre']} x{it['cantidad']}  -  {it['precio_unitario']} each")
        y -= 20

    c.drawString(50, y - 20, f"Total: {total}")

    # Generar QR con info básica
    qr = qrcode.make(f"pedido:{pedido['id']};monto:{total}")
    qr_io = io.BytesIO()
    qr.save(qr_io, format='PNG')
    qr_io.seek(0)
    img = Image.open(qr_io)
    img_path = "/tmp/qr.png"
    img.save(img_path)

    c.drawImage(img_path, 400, height - 200, width=120, height=120)
    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer.getvalue()


def guardar_archivo_bytes(path, data_bytes):
    with open(path, "wb") as f:
        f.write(data_bytes)
    return path
