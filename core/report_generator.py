from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import time

def generate_pdf(data):
    filename = f"reports/report_{int(time.time())}.pdf"
    c = canvas.Canvas(filename, pagesize=A4)

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, 800, "NeuroSec Malware Scan Report")

    c.setFont("Helvetica", 12)
    y = 760

    for key, value in data.items():
        c.drawString(50, y, f"{key}: {value}")
        y -= 20

    c.save()
    return filename
