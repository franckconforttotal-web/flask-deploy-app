#!/usr/bin/env python3
"""
Enviar PDF por email usando SMTP de Gmail de Confort Total BCN.
Uso: python3 enviar_email.py --para email@ejemplo.com --asunto "..." --pdf /ruta/al.pdf --cuerpo "..."
"""
import smtplib, ssl, argparse
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER = "franck.conforttotal@gmail.com"
PASSWORD = "izwu chwe wjvo xhzu"

def enviar_email(destinatario, asunto, cuerpo, pdf_path=None):
    msg = MIMEMultipart()
    msg["From"] = f"Total Comfort BCN <{SENDER}>"
    msg["To"] = destinatario
    msg["Subject"] = asunto
    msg.attach(MIMEText(cuerpo, "plain"))

    if pdf_path:
        with open(pdf_path, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", f'attachment; filename="{pdf_path.split("/")[-1]}"')
        msg.attach(part)

    context = ssl.create_default_context()
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.ehlo()
        server.starttls(context=context)
        server.ehlo()
        server.login(SENDER, PASSWORD)
        server.sendmail(SENDER, destinatario, msg.as_string())
    print(f"✅ Email enviado a {destinatario}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--para", required=True)
    parser.add_argument("--asunto", required=True)
    parser.add_argument("--cuerpo", default="")
    parser.add_argument("--pdf")
    args = parser.parse_args()
    enviar_email(args.para, args.asunto, args.cuerpo, args.pdf)
