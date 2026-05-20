import os
from flask import Flask, render_template, jsonify

def create_app():
    # Ensure template and static folders are resolved from project root, not the app package
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    app = Flask(__name__,
                template_folder=os.path.join(base_dir, 'templates'),
                static_folder=os.path.join(base_dir, 'static'),
                static_url_path='/static')

    @app.route('/')
    def home():
        return render_template('index.html')

    @app.route('/health')
    def health():
        return jsonify({"status": "healthy", "version": "1.0.0"})

    return app
