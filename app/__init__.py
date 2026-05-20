from flask import Flask

def create_app():
    app = Flask(__name__)
    
    @app.route('/')
    def home():
        return "<h1>Hello from Hermes Deploy!</h1><p>Deployed via GitHub Actions 🚀</p>"
    
    @app.route('/health')
    def health():
        return {"status": "healthy", "version": "1.0.0"}
    
    return app
