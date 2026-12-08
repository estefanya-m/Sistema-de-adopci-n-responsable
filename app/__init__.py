from flask import Flask
from config import Config
from .extensions import db, migrate, login_manager, csrf


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Inicia sesión para continuar."

    # Importar modelos para que Alembic los vea
    from . import models

    @login_manager.user_loader
    def cargar_usuario(user_id):
        return db.session.get(models.Usuario, int(user_id))

    # Registrar los módulos (Blueprints)
    from .auth import bp as auth_bp
    from .main import bp as main_bp
    from .mascotas import bp as mascotas_bp
    from .adopciones import bp as adopciones_bp
    from .seguimientos import bp as seguimientos_bp
    from .admin import bp as admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(mascotas_bp, url_prefix="/mascotas")
    app.register_blueprint(adopciones_bp, url_prefix="/adopciones")
    app.register_blueprint(seguimientos_bp, url_prefix="/seguimientos")
    app.register_blueprint(admin_bp, url_prefix="/admin")

    return app
