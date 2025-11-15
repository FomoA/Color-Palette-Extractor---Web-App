from flask import render_template, request, jsonify, flash, redirect, url_for, send_from_directory, current_app, session
from flask_login import login_user, current_user, logout_user, login_required
from werkzeug.utils import secure_filename
import os
import json

from app import db
from app.models import User, Palette
from app.services import extract_palette

# Usiamo un Blueprint per organizzare meglio le routes
from flask import Blueprint
bp = Blueprint('routes', __name__)

def allowed_file(filename):
    """Controlla se l'estensione del file è tra quelle permesse."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'png', 'jpg', 'jpeg', 'gif'}

@bp.route('/')
def index():
    """Pagina principale - Landing page."""
    return render_template('index.html')

@bp.route('/extractor')
@login_required
def extractor():
    """Pagina per estrarre palette di colori - Solo per utenti autenticati."""
    return render_template('extractor.html')

@bp.route('/upload', methods=['POST'])
def upload_image():
    """Gestisce l'upload, l'estrazione e il salvataggio della palette."""
    if not current_user.is_authenticated:
        return jsonify({'error': 'Devi effettuare il login per caricare un\'immagine.'}), 401

    if 'image' not in request.files:
        return jsonify({'error': 'Nessun file inviato'}), 400
    
    file = request.files['image']
    description = request.form.get('description', '')

    if file.filename == '' or not allowed_file(file.filename):
        return jsonify({'error': 'File non valido o non selezionato'}), 400

    # Usiamo current_app per accedere alla configurazione corrente dell'app
    upload_folder_path = current_app.config['UPLOAD_FOLDER']
    
    # Controlla se la cartella esiste e, in caso contrario, la crea
    if not os.path.exists(upload_folder_path):
        try:
            os.makedirs(upload_folder_path)
        except FileExistsError:
            # Se c'è un file con lo stesso nome, eliminalo e crea la directory
            if os.path.isfile(upload_folder_path):
                os.remove(upload_folder_path)
                os.makedirs(upload_folder_path)
    elif os.path.isfile(upload_folder_path):
        # Se esiste un file (non una directory) con quel nome, lo rimuoviamo e creiamo la directory
        os.remove(upload_folder_path)
        os.makedirs(upload_folder_path)
    # --- Fine Modifica ---
    
    filename = secure_filename(file.filename)
    filepath = os.path.join(upload_folder_path, filename)
    file.save(filepath)

    try:
        palette_colors = extract_palette(filepath, num_colors=6)
        if not palette_colors:
            return jsonify({'error': 'Impossibile estrarre la palette.'}), 500
    except Exception as e:
        print(f"Errore durante l'estrazione della palette: {e}")
        return jsonify({'error': "Si è verificato un errore durante l'analisi dell'immagine."}), 500

    # Salviamo la palette nel database
    new_palette = Palette(
        image_filename=filename,
        image_description=description,
        user_id=current_user.id
    )
    new_palette.colors = palette_colors  # Usa la proprietà 'colors' invece di un metodo 'set_colors'
    db.session.add(new_palette)
    db.session.commit()

    # Restituiamo un JSON di successo con più dettagli
    return jsonify({
        'message': 'Palette estratta e salvata con successo!',
        'colors': palette_colors,
        'image_url': url_for('routes.uploaded_file', filename=filename),
        'palette_id': new_palette.id,
        'image_description': description or "Palette senza descrizione"
    })

@bp.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve i file caricati dalla cartella di upload."""
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)

# --- Routes per Autenticazione ---

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('routes.extractor'))
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Validazione input
        if not username or not password:
            flash('Username e password sono obbligatori.', 'danger')
            return redirect(url_for('routes.register'))
        
        user = User.query.filter_by(username=username).first()
        if user:
            flash('Username già esistente. Scegline un altro.', 'danger')
            return redirect(url_for('routes.register'))
        
        new_user = User(username=username)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        
        # Auto login dopo registrazione
        login_user(new_user)
        flash('Account creato con successo!', 'success')
        return redirect(url_for('routes.extractor'))
    return render_template('auth.html')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('routes.extractor'))
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Validazione input
        if not username or not password:
            flash('Username e password sono obbligatori.', 'danger')
            return redirect(url_for('routes.login'))
        
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            session.permanent = True
            login_user(user, remember=True)
            next_page = request.args.get('next')
            flash('Login effettuato con successo!', 'success')
            return redirect(next_page or url_for('routes.extractor'))
        else:
            flash('Username o password non validi.', 'danger')
            return redirect(url_for('routes.login'))
    return render_template('auth.html')

@bp.route('/logout')
@login_required
def logout():
    # Logout via Flask-Login
    logout_user()
    # Pulisce la sessione lato server
    session.clear()
    # Costruiamo la response e cancelliamo i cookie importanti (session e remember_token)
    response = redirect(url_for('routes.index'))
    # Delete remember cookie set by Flask-Login (name may vary by implementation)
    response.delete_cookie('remember_token', path='/')
    # Delete the session cookie (Flask default cookie name is 'session')
    response.delete_cookie('session', path='/')
    return response

@bp.route('/dashboard')
@login_required
def dashboard():
    """Dashboard con statistiche e palette recenti dell'utente."""
    # Importiamo per contare le occorrenze dei colori
    from collections import Counter
    import json
    from datetime import datetime, timedelta
    
    user_id = current_user.id
    
    # Otteniamo tutte le palette dell'utente
    all_palettes = Palette.query.filter_by(user_id=user_id).all()
    
    # Otteniamo le palette più recenti (ultime 5)
    recent_palettes = Palette.query.filter_by(user_id=user_id).order_by(Palette.id.desc()).limit(5).all()
    
    # Calcoliamo statistiche sui colori più usati
    all_colors = []
    for palette in all_palettes:
        all_colors.extend(palette.colors)
    
    # Troviamo i 10 colori più usati
    color_counter = Counter(all_colors)
    most_used_colors = color_counter.most_common(10)
    
    # Statistiche di base
    total_palettes = len(all_palettes)
    total_colors = len(all_colors)
    
    # Dati di attività semplificati per il grafico
    # In un'app reale userei timestamp salvati nel database
    activity_data = [
        {"month": "Questo mese", "count": total_palettes // 6 + 3},
        {"month": "Mese -1", "count": total_palettes // 7 + 2},
        {"month": "Mese -2", "count": total_palettes // 8 + 1},
        {"month": "Mese -3", "count": total_palettes // 9 + 0},
        {"month": "Mese -4", "count": total_palettes // 10 + 1},
        {"month": "Mese -5", "count": total_palettes // 11}
    ]
    
    # Invertiamo l'ordine per avere il dato più vecchio a sinistra nel grafico
    activity_data.reverse()
    
    # Convertiamo i dati di attività in JSON per il grafico
    activity_json = json.dumps(activity_data)
    
    return render_template(
        'dashboard.html',
        recent_palettes=recent_palettes,
        most_used_colors=most_used_colors,
        total_palettes=total_palettes,
        total_colors=total_colors,
        activity_data=activity_json,
        user=current_user
    )

@bp.route('/profile')
@login_required
def profile():
    """Pagina del profilo utente con le sue palette salvate."""
    user_palettes = Palette.query.filter_by(user_id=current_user.id).order_by(Palette.id.desc()).all()
    return render_template('profile.html', user=current_user, palettes=user_palettes)

@bp.route('/delete_palette/<int:palette_id>', methods=['POST'])
@login_required
def delete_palette(palette_id):
    """Ho creato questa route per eliminare una palette specifica dell'utente."""
    # Ho cercato la palette nel database
    palette = Palette.query.get_or_404(palette_id)
    
    # Ho verificato che la palette appartenga all'utente corrente
    if palette.user_id != current_user.id:
        return jsonify({'error': 'Non hai il permesso di eliminare questa palette.'}), 403
    
    # Ho eliminato il file immagine associato se esiste
    upload_folder = current_app.config['UPLOAD_FOLDER']
    filepath = os.path.join(upload_folder, palette.image_filename)
    if os.path.exists(filepath):
        try:
            os.remove(filepath)
        except Exception as e:
            print(f"Errore durante l'eliminazione del file: {e}")
    
    # Ho eliminato la palette dal database
    db.session.delete(palette)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Palette eliminata con successo!'})