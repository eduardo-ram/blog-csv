from flask import Flask
from .main import main as main_bp
from .admin import admin as admin_bp
from .persistence import ensure_csv_exists, load_posts

def create_app():
    app = Flask(__name__)
    app.secret_key = 'secret'
    ensure_csv_exists()
    app.posts = load_posts()
    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')
    return app
