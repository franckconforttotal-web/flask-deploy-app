import os
import smtplib
import json
import logging
from datetime import datetime
from email.message import EmailMessage
from flask import Flask, render_template, jsonify, request, flash, redirect, url_for

logger = logging.getLogger(__name__)

# --- Config from env vars ---
SMTP_HOST = os.environ.get("SMTP_HOST", "")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))
SMTP_USER = os.environ.get("SMTP_USER", "")
SMTP_PASS = os.environ.get("SMTP_PASS", "")
SMTP_FROM = os.environ.get("SMTP_FROM", "noreply@conforttotalbcn.com")
SMTP_TO = os.environ.get("SMTP_TO", "info@conforttotalbcn.com")
SUBMISSIONS_DIR = os.environ.get("SUBMISSIONS_DIR", "/opt/flask-app/submissions")
USE_SMTP = bool(SMTP_HOST and SMTP_USER and SMTP_PASS)


def send_email_notification(data: dict) -> bool:
    """Send form data via SMTP. Returns True if sent, False otherwise."""
    if not USE_SMTP:
        return False

    msg = EmailMessage()
    msg["From"] = SMTP_FROM
    msg["To"] = SMTP_TO
    msg["Subject"] = f"Nuevo contacto: {data.get('asunto', 'Sin asunto')} - Confort Total BCN"

    body = f"""
Nuevo mensaje recibido desde la web de Confort Total BCN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Nombre:     {data.get('nombre', '—')}
Email:      {data.get('email', '—')}
Teléfono:   {data.get('telefono', '—')}
Asunto:     {data.get('asunto', '—')}

Mensaje:
{data.get('mensaje', '—')}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Recibido: {data.get('fecha', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))}
    """.strip()
    msg.set_content(body)

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=10) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASS)
            server.send_message(msg)
        logger.info("Email sent to %s about %s", SMTP_TO, data.get("email"))
        return True
    except Exception as e:
        logger.warning("Failed to send email: %s", e)
        return False


def save_submission_to_file(data: dict) -> str:
    """Save form submission to a JSON lines file. Returns file path."""
    os.makedirs(SUBMISSIONS_DIR, exist_ok=True)
    today = datetime.now().strftime("%Y-%m-%d")
    filepath = os.path.join(SUBMISSIONS_DIR, f"submissions-{today}.jsonl")
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False) + "\n")
    return filepath


def create_app():
    # Ensure template and static folders are resolved from project root, not the app package
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    app = Flask(__name__,
                template_folder=os.path.join(base_dir, "templates"),
                static_folder=os.path.join(base_dir, "static"),
                static_url_path="/static")
    app.secret_key = os.environ.get("FLASK_SECRET_KEY", "confort-total-bcn-secret-key-change-me")

    @app.route("/")
    def home():
        return render_template("index.html")

    @app.route("/contact", methods=["POST"])
    def contact():
        data = {
            "nombre": request.form.get("nombre", "").strip(),
            "email": request.form.get("email", "").strip(),
            "telefono": request.form.get("telefono", "").strip(),
            "asunto": request.form.get("asunto", "").strip(),
            "mensaje": request.form.get("mensaje", "").strip(),
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "ip": request.remote_addr or "",
        }

        # Validate required fields
        if not data["nombre"] or not data["email"] or not data["mensaje"]:
            flash("Por favor, completa los campos obligatorios (Nombre, Email y Mensaje).", "error")
            return redirect(url_for("home") + "#contacto")

        # Save to file (always)
        filepath = save_submission_to_file(data)
        logger.info("Submission saved: %s from %s", filepath, data["email"])

        # Try sending email
        email_sent = send_email_notification(data)

        if email_sent:
            flash("¡Mensaje enviado con éxito! Te responderemos en menos de 2 horas.", "success")
        else:
            flash("¡Mensaje recibido! Te contactaremos pronto.", "success")

        return redirect(url_for("home") + "#contacto")

    @app.route("/health")
    def health():
        return jsonify({"status": "healthy", "version": "1.0.0"})

    return app
