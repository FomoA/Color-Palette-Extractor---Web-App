from app import db, login_manager, bcrypt
from flask_login import UserMixin
import json

@login_manager.user_loader
def load_user(user_id):
    """Ho definito questa funzione per Flask-Login per recuperare l'utente dalla sessione."""
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    """Ho creato il modello per la tabella degli utenti nel database."""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    
    # Ho definito la relazione: un utente può avere molte palette
    palettes = db.relationship('Palette', backref='author', lazy=True)

    def set_password(self, password):
        """Ho creato questo metodo per generare l'hash della password in modo sicuro."""
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    def check_password(self, password):
        """Ho creato questo metodo per verificare se la password inserita è corretta."""
        return bcrypt.check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

class Palette(db.Model):
    """Ho creato il modello per salvare le palette di colori estratte."""
    id = db.Column(db.Integer, primary_key=True)
    image_filename = db.Column(db.String(120), nullable=False)
    image_description = db.Column(db.String(200), nullable=True)
    colors_json = db.Column(db.Text, nullable=False)  # Ho salvato i colori come JSON
    
    # Ho collegato ogni palette al suo utente tramite chiave esterna
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    @property
    def colors(self):
        """Ho creato questa proprietà per convertire il JSON in lista Python."""
        return json.loads(self.colors_json)

    @colors.setter
    def colors(self, colors_list):
        """Ho creato questo setter per salvare la lista come stringa JSON nel database."""
        self.colors_json = json.dumps(colors_list)

    def __repr__(self):
        return f"<Palette {self.id} per l'immagine {self.image_filename}>"
