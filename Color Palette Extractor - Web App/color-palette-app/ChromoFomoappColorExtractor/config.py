import os
from datetime import timedelta

# Ho ottenuto il percorso assoluto della cartella del progetto
basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    # Ho definito la chiave segreta per firmare le sessioni e i cookie
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'una-chiave-segreta-molto-difficile-da-indovinare'

    # Ho costruito il percorso per il database SQLite
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False  # Disabilito il tracking delle modifiche per performance

    # Ho impostato la cartella dove salvare le immagini caricate
    UPLOAD_FOLDER = os.path.join(basedir, 'uploads')

    # Ho configurato la durata delle sessioni
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)  # La sessione dura 7 giorni
    
    # Ho impostato i cookie per maggiore sicurezza
    SESSION_COOKIE_HTTPONLY = True   # Il cookie non è accessibile da JavaScript
    SESSION_COOKIE_SAMESITE = 'Lax'  # Proteggo da attacchi CSRF
    SESSION_COOKIE_SECURE = False    # Imposterei True in produzione con HTTPS

    # Ho configurato la durata del "ricordami" al login
    REMEMBER_COOKIE_DURATION = timedelta(days=7)
