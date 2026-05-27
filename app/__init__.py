from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from .config import Config

db = SQLAlchemy()
migrate = Migrate()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)

    # Registrar Blueprints
    from .blueprints.medicos import bp_medicos
    from .blueprints.pacientes import bp_pacientes
    from .blueprints.citas import bp_citas

    app.register_blueprint(bp_medicos, url_prefix='/medicos')
    app.register_blueprint(bp_pacientes, url_prefix='/pacientes')
    app.register_blueprint(bp_citas, url_prefix='/citas')

    # Ruta principal redirige al inicio
    from flask import redirect, url_for

    @app.route('/')
    def index():
        return redirect(url_for('bp_medicos.listar'))

    return app
