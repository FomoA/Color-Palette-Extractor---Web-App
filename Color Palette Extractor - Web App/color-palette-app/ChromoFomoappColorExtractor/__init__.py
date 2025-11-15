from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
import os

# Ho inizializzato le estensioni Flask che userò nell'applicazione
db = SQLAlchemy()
login_manager = LoginManager()
bcrypt = Bcrypt()

# Ho configurato dove reindirizzare l'utente se prova ad accedere senza login
login_manager.login_view = 'routes.login'
login_manager.login_message = 'Per favore, effettua il login per accedere a questa pagina.'

# Ho impostato una protezione aggiuntiva per le sessioni (se disponibile)
try:
    # Alcune versioni di flask-login supportano ancora session_protection
    login_manager.session_protection = 'strong'
except Exception:
    pass

def create_app(config_class=Config):
    """Factory per creare l'istanza dell'applicazione."""
    # Ho creato l'istanza Flask
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Ho collegato le estensioni all'applicazione
    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    # Ho configurato i cookie per maggiore sicurezza
    app.config.setdefault('SESSION_COOKIE_HTTPONLY', True)  # Impedisco accesso da JavaScript
    app.config.setdefault('SESSION_COOKIE_SAMESITE', 'Lax')  # Proteggo da attacchi CSRF

    # Mi sono assicurato che la cartella uploads esista
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])

    # Ho registrato il Blueprint con tutte le routes
    from app.routes import bp as routes_bp
    app.register_blueprint(routes_bp)

    return app
