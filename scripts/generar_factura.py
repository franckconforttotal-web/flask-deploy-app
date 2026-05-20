#!/usr/bin/env python3
"""
Generar factura PDF profesional en español para Confort Total BCN.
Uso: python3 generar_factura.py [--cliente "Nombre"] [--concepto "..." ] [--cantidad 1] [--precio 200] [--moneda EUR]
"""
from fpdf import FPDF
import argparse, os
from datetime import datetime

def generar_factura(cliente="Confort Total BCN", concepto="Servicio de Instalación de Climatización",
                    cantidad=1, precio=200.00, moneda="EUR",
                    output=None):
    if output is None:
        numero = datetime.now().strftime("%Y%m%d_%H%M%S")
        output = f"/root/factura_{numero}.pdf"

    total = cantidad * precio
    iva = total * 0.21
    total_con_iva = total + iva

    pdf = FPDF(orientation='P', unit='mm', format='A4')
    pdf.add_page()

    ACCENT = (37, 99, 235)
    DARK = (30, 30, 60)
    GRAY = (100, 116, 139)
    ORANGE = (244, 105, 20)

    # Header bar
    pdf.set_fill_color(*ACCENT)
    pdf.rect(0, 0, 210, 8, 'F')

    # Logo
    logo_path = "/root/logo-confort-total-bcn.jpg"
    if os.path.exists(logo_path):
        pdf.image(logo_path, x=10, y=12, w=18, h=18)

    pdf.set_y(20)
    pdf.set_font('Helvetica', 'B', 24)
    pdf.set_text_color(*DARK)
    pdf.cell(0, 10, 'FACTURA', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font('Helvetica', '', 10)
    pdf.set_text_color(*GRAY)
    pdf.cell(0, 5, 'Confort Total BCN  |  Calle Industria 19, Sant Boi de Llobregat, Barcelona', new_x="LMARGIN", new_y="NEXT")
    pdf.set_draw_color(*ACCENT)
    pdf.set_line_width(0.5)
    pdf.line(10, pdf.get_y()+3, 200, pdf.get_y()+3)
    pdf.ln(8)

    # Cliente
    pdf.set_font('Helvetica', 'B', 10)
    pdf.set_text_color(*DARK)
    pdf.cell(0, 6, 'FACTURAR A:', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font('Helvetica', '', 9)
    pdf.set_text_color(*DARK)
    pdf.cell(0, 5, cliente, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    # Meta
    pdf.set_font('Helvetica', 'B', 9)
    pdf.set_text_color(*GRAY)
    pdf.cell(90, 5, 'FECHA DE EMISION', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font('Helvetica', '', 10)
    pdf.set_text_color(*DARK)
    pdf.cell(90, 6, datetime.now().strftime('%d de %B de %Y'), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font('Helvetica', 'B', 9)
    pdf.set_text_color(*GRAY)
    pdf.cell(90, 5, 'ESTADO', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font('Helvetica', 'B', 10)
    pdf.set_text_color(234, 179, 8)
    pdf.cell(90, 6, 'BORRADOR', new_x="LMARGIN", new_y="NEXT")

    # Tabla
    pdf.ln(8)
    pdf.set_fill_color(245, 247, 250)
    pdf.rect(10, pdf.get_y(), 190, 8, 'F')
    yh = pdf.get_y()
    for x, w, label in [(10, 120, 'DESCRIPCION'), (132, 22, 'CANT.'), (156, 22, 'PRECIO'), (180, 20, 'TOTAL')]:
        pdf.set_xy(x, yh)
        pdf.set_font('Helvetica', 'B', 9)
        pdf.set_text_color(*GRAY)
        pdf.cell(w, 8, label)
    pdf.line(10, pdf.get_y()-0.5, 200, pdf.get_y()-0.5)
    pdf.ln(10)

    yi = pdf.get_y()
    pdf.set_font('Helvetica', 'B', 10)
    pdf.set_text_color(*DARK)
    pdf.set_xy(10, yi); pdf.cell(120, 6, concepto)
    pdf.set_xy(132, yi); pdf.cell(22, 6, str(cantidad), align='R')
    pdf.set_xy(156, yi); pdf.cell(22, 6, f'{precio:.2f}', align='R')
    pdf.set_xy(178, yi); pdf.set_font('Helvetica', 'B', 10); pdf.cell(22, 6, f'{total:.2f}', align='R')
    pdf.set_y(yi + 10)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())

    pdf.ln(8)
    pdf.set_font('Helvetica', '', 9)
    pdf.set_text_color(*GRAY)
    pdf.cell(160, 6, 'Subtotal', align='R')
    pdf.set_font('Helvetica', '', 10)
    pdf.set_text_color(*DARK)
    pdf.cell(22, 6, f'{total:.2f}', align='R', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font('Helvetica', '', 9)
    pdf.set_text_color(*GRAY)
    pdf.cell(160, 6, 'IVA (21%)', align='R')
    pdf.set_font('Helvetica', '', 10)
    pdf.set_text_color(*DARK)
    pdf.cell(22, 6, f'{iva:.2f}', align='R', new_x="LMARGIN", new_y="NEXT")

    pdf.ln(4)
    pdf.set_draw_color(*DARK)
    pdf.set_line_width(0.5)
    pdf.line(130, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(4)
    pdf.set_font('Helvetica', 'B', 12)
    pdf.set_text_color(*DARK)
    pdf.cell(160, 8, f'Total {moneda}', align='R')
    pdf.set_font('Helvetica', 'B', 14)
    pdf.set_text_color(*ACCENT)
    pdf.cell(22, 8, f'{total_con_iva:.2f}', align='R', new_x="LMARGIN", new_y="NEXT")

    pdf.ln(12)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(5)
    pdf.set_font('Helvetica', 'B', 9)
    pdf.set_text_color(*GRAY)
    pdf.cell(0, 5, 'NOTAS', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font('Helvetica', '', 8)
    pdf.set_text_color(*GRAY)
    pdf.cell(0, 4, 'Gracias por su confianza!', new_x="LMARGIN", new_y="NEXT")

    pdf.set_y(265)
    pdf.set_font('Helvetica', '', 7)
    pdf.set_text_color(*GRAY)
    pdf.cell(0, 4, 'Total Comfort BCN  |  Org ID: 925073211', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 4, f'Generado el {datetime.now().strftime("%d de %B de %Y")}', align='C')

    pdf.output(output)
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generar factura PDF")
    parser.add_argument("--cliente", default="Confort Total BCN")
    parser.add_argument("--concepto", default="Servicio de Instalación de Climatización")
    parser.add_argument("--cantidad", type=int, default=1)
    parser.add_argument("--precio", type=float, default=200.0)
    parser.add_argument("--moneda", default="EUR")
    parser.add_argument("--output")
    args = parser.parse_args()
    path = generar_factura(args.cliente, args.concepto, args.cantidad, args.precio, args.moneda, args.output)
    print(f"Factura generada: {path}")
