# ITS ICT Piemonte
## Anno Scolastico 2025/2026

# Progetto: ChromoFOMO - Color Palette Extractor

**Materia:** Programmazione Python  
**Docente:** Massimo Papà  
**Studente:** Achille Fomo

---

## a. Oggetto

Ho sviluppato una web app full stack denominata **ChromoFOMO** (Chrome + FOMO) che permette di caricare immagini e ottenere automaticamente l'analisi completa delle palette cromatiche. L'applicazione offre due modalità di visualizzazione distinte: una **Hollywood View** per professionisti del cinema e fotografia, e una **Beginner View** semplificata per utenti alle prime armi. Tutti i dati vengono salvati in un database relazionale per consultazioni future, con sistema di autenticazione utente e dashboard personale.

## b. Scopo

Come filmmaker e fotografo, il mio lavoro quotidiano con i colori è fondamentale sia per il color grading cinematografico sia per la ricerca di nuove ispirazioni visive. Ho creato ChromoFOMO dall'esigenza di avere uno strumento professionale che unisse la mia passione per le immagini con il mio percorso di studi da sviluppatore full stack.

Il mio obiettivo è stato creare un'applicazione web accessibile e potente che:
- Identifichi istantaneamente i colori dominanti di qualsiasi immagine
- Fornisca analisi cromatiche avanzate (temperatura, saturazione, distribuzione)
- Permetta di salvare e organizzare palette personali
- Offra interfacce ottimizzate per diversi livelli di competenza
- Dimostri le mie competenze complete di backend, frontend, database e UX design

## c. Analisi Tecnica

### Architettura Tecnica

Ho realizzato il progetto in **Python 3.12+** ed è compatibile con sistemi GNU/Linux e Windows. Ho seguito il pattern architetturale **MVC (Model-View-Controller)** per una web application full stack moderna.

#### Backend
- **Framework:** Flask 3.1.2 con architettura modulare
- **ORM:** SQLAlchemy per gestione database relazionale
- **Autenticazione:** Flask-Login con password hashing (Bcrypt)
- **Image Processing:** 
  - OpenCV (cv2) per elaborazione avanzata delle immagini
  - NumPy per calcoli matriciali e analisi cromatica
  - Pillow (PIL) per gestione formati immagine
  - ColorThief per estrazione palette dominanti
- **Analisi Avanzata:**
  - Matplotlib per generazione grafici cromatici
  - Scikit-learn per clustering K-means dei colori
  - SciPy per calcoli statistici su distribuzione cromatica
  - Seaborn per visualizzazioni avanzate

#### Frontend
- **HTML5 semantico** con template engine Jinja2
- **CSS3 moderno** con variabili CSS, gradients e animazioni
- **JavaScript vanilla** per interattività (canvas, drag & drop, AJAX)
- **Design System:** Palette cromatica americana con colori ben definiti
  - ROSSO (#FF6B6B)
  - BLU (#4facfe) 
  - GIALLO (#FFD700)
  - VERDE (#43e97b)
  - VIOLA (#9b59b6)
- **Responsive Design:** Layout ottimizzato per desktop, tablet e mobile
- **Animazioni:** Effetti cinematografici ispirati a Hollywood (film reels, orbiting colors, flip cards 3D)

#### Algoritmi Implementati

##### 1. Estrazione Palette con K-means Clustering

Ho implementato un algoritmo di clustering K-means per identificare i colori dominanti nelle immagini:

```python
def extract_palette_kmeans(image_path, n_colors=5):
    """
    Estrae palette usando K-means clustering
    """
    # Carico l'immagine con OpenCV
    img = cv2.imread(image_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Reshape dell'immagine in array 2D di pixel
    pixels = img.reshape(-1, 3)
    
    # Applico K-means per trovare i cluster di colori
    kmeans = KMeans(n_clusters=n_colors, random_state=42)
    kmeans.fit(pixels)
    
    # Ottengo i centri dei cluster (colori dominanti)
    colors = kmeans.cluster_centers_.astype(int)
    
    # Calcolo la percentuale di ogni colore
    labels = kmeans.labels_
    counts = np.bincount(labels)
    percentages = (counts / len(labels)) * 100
    
    return colors, percentages
```

**Flow del processo:**
1. Caricamento immagine con OpenCV
2. Conversione spazio colore BGR → RGB
3. Reshape matrice pixel in array bidimensionale
4. Applicazione algoritmo K-means
5. Estrazione centri cluster (colori dominanti)
6. Calcolo distribuzione percentuale

##### 2. Analisi Cromatica Avanzata

Ho sviluppato funzioni per analizzare le proprietà cromatiche:

```python
def analyze_color_temperature(palette):
    """
    Calcola la temperatura cromatica media
    Warm colors (rosso, giallo, arancione) > 0
    Cool colors (blu, verde, viola) < 0
    """
    temps = []
    for color in palette:
        r, g, b = color
        # Formula temperatura: (R + Y) - (B + G)
        temp = (r + (r + g) / 2) - (b + g)
        temps.append(temp)
    
    avg_temp = np.mean(temps)
    return "warm" if avg_temp > 0 else "cool"

def calculate_saturation(rgb):
    """
    Calcola la saturazione di un colore RGB
    """
    r, g, b = rgb
    max_val = max(r, g, b)
    min_val = min(r, g, b)
    
    if max_val == 0:
        return 0
    
    saturation = ((max_val - min_val) / max_val) * 100
    return round(saturation, 2)
```

##### 3. Conversione Formati Colore

Ho implementato funzioni di conversione tra diversi spazi colore:

```python
def rgb_to_hex(rgb):
    """RGB (255,255,255) -> HEX #FFFFFF"""
    return '#{:02x}{:02x}{:02x}'.format(rgb[0], rgb[1], rgb[2])

def rgb_to_hsl(rgb):
    """RGB -> HSL (Hue, Saturation, Lightness)"""
    r, g, b = [x / 255.0 for x in rgb]
    max_val = max(r, g, b)
    min_val = min(r, g, b)
    diff = max_val - min_val
    
    # Calcolo Lightness
    l = (max_val + min_val) / 2
    
    if diff == 0:
        h = s = 0
    else:
        # Calcolo Saturation
        s = diff / (2 - max_val - min_val) if l > 0.5 else diff / (max_val + min_val)
        
        # Calcolo Hue
        if max_val == r:
            h = (g - b) / diff + (6 if g < b else 0)
        elif max_val == g:
            h = (b - r) / diff + 2
        else:
            h = (r - g) / diff + 4
        h /= 6
    
    return (int(h * 360), int(s * 100), int(l * 100))
```

#### Database
- **SQLite** per ambiente di sviluppo
- **Schema relazionale:**
  - Tabella `users` (id, username, email, password_hash, created_at)
  - Tabella `color_palettes` (id, user_id, image_path, colors, analysis_data, created_at)
- **Relazioni:** One-to-Many (un utente può avere multiple palette)

## d. Commenti su Procedure Implementate

### Sistema di Autenticazione Sicuro

Ho implementato un sistema di autenticazione completo utilizzando Flask-Login e Bcrypt per garantire la sicurezza:

```python
from flask_bcrypt import Bcrypt
from flask_login import LoginManager, login_user, logout_user

bcrypt = Bcrypt(app)
login_manager = LoginManager(app)

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    
    # Hash della password con Bcrypt
    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
    
    # Creazione nuovo utente
    new_user = User(username=username, email=email, password=hashed_password)
    db.session.add(new_user)
    db.session.commit()
    
    return redirect(url_for('login'))
```

**Aspetti importanti:**
- Le password non vengono mai salvate in chiaro
- Utilizzo di salt automatico con Bcrypt
- Validazione email e username univoci
- Protezione route con decorator `@login_required`

### Upload e Validazione Immagini

Ho creato un sistema robusto per gestire l'upload delle immagini:

```python
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp', 'bmp'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        return jsonify({'error': 'No file'}), 400
    
    file = request.files['file']
    
    # Validazione estensione
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid format'}), 400
    
    # Validazione dimensione
    file.seek(0, os.SEEK_END)
    file_length = file.tell()
    if file_length > MAX_FILE_SIZE:
        return jsonify({'error': 'File too large'}), 400
    file.seek(0)
    
    # Salvataggio sicuro
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    return jsonify({'success': True, 'path': filepath})
```

### Processing Asincrono con AJAX

Per evitare che l'interfaccia si blocchi durante l'elaborazione delle immagini, ho implementato chiamate AJAX:

```javascript
function extractPalette(imagePath) {
    // Mostro loading spinner
    showLoader();
    
    // Chiamata AJAX al backend
    fetch('/api/extract', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({image_path: imagePath})
    })
    .then(response => response.json())
    .then(data => {
        hideLoader();
        displayPalette(data.colors);
        displayAnalysis(data.analysis);
    })
    .catch(error => {
        hideLoader();
        showError('Errore durante l\'estrazione');
    });
}
```

### Ottimizzazione Performance

Ho implementato diverse ottimizzazioni per migliorare le performance:

1. **Resize automatico immagini grandi:**
```python
def resize_image(image_path, max_size=800):
    """Ridimensiona immagini troppo grandi per velocizzare il processing"""
    img = Image.open(image_path)
    
    if max(img.size) > max_size:
        img.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
        img.save(image_path)
```

2. **Caching risultati K-means:**
```python
from functools import lru_cache

@lru_cache(maxsize=100)
def get_cached_palette(image_hash):
    """Cache delle palette già estratte"""
    return extract_palette_kmeans(image_hash)
```

3. **Lazy loading delle immagini nel dashboard:**
```javascript
// Caricamento immagini solo quando entrano nel viewport
const imageObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const img = entry.target;
            img.src = img.dataset.src;
            imageObserver.unobserve(img);
        }
    });
});
```

## e. Guida Utente: Input e Output

1. **Sistema di Autenticazione**
   - Registrazione utente con email validation
   - Login/Logout sicuro con sessioni Flask
   - Password hashing con Bcrypt
   - Protezione route con @login_required decorator

2. **Upload e Analisi Immagini**
   - Drag & drop interface con preview istantanea
   - Supporto formati: JPG, PNG, WEBP, BMP
   - Validazione dimensione file (max 16MB)
   - Processing server-side con OpenCV

3. **Estrazione Palette Cromatica**
   - Algoritmo K-means clustering per identificare 5-8 colori dominanti
   - Calcolo percentuale di distribuzione per ogni colore
   - Conversione formati: RGB, HEX, HSL, HSV
   - Analisi temperatura colore (warm/cool)
   - Calcolo saturazione media e luminosità

4. **Dual-View Interface**
   - **Hollywood View:** Dashboard professionale con grafici interattivi, analisi cromatica avanzata, statistiche dettagliate
   - **Beginner View:** Interfaccia semplificata con palette visiva, colori grandi e chiari, nomi colori user-friendly

5. **Dashboard Personale**
   - Visualizzazione storico palette estratte
   - Statistiche utente (totale palette, colore più usato, temperatura media)
   - Ricerca e filtraggio palette salvate
   - Export palette in vari formati

6. **Hero Section Cinematografica**
   - Animazione flip-card 3D con effetto Hollywood
   - Showcase palette famose (Blockbuster, Noir, Indie)
   - Elementi decorativi animati (film reels, orbiting colors, floating bubbles)
   - Mini palette cards interattive

## e. Guida Utente: Input e Output

### Come Utilizzare ChromoFOMO

#### 1. Registrazione e Login

**INPUT:**
- Username (minimo 3 caratteri)
- Email valida
- Password (minimo 6 caratteri)

**PROCESSO:**
1. Visitare la home page `http://localhost:5000`
2. Cliccare su "Register" nella navbar
3. Compilare il form di registrazione
4. Dopo la registrazione, fare login con le credenziali

**OUTPUT:**
- Account utente creato
- Accesso alla dashboard personale
- Possibilità di salvare palette

#### 2. Estrazione Palette da Immagine

**INPUT:**
- Immagine in formato: JPG, PNG, WEBP, BMP
- Dimensione massima: 16MB
- Risoluzione consigliata: 800x800 px - 2000x2000 px

**PROCESSO:**
1. Andare su "Extractor" dalla navbar
2. **Opzione A - Drag & Drop:**
   - Trascinare l'immagine nell'area di upload
   - L'immagine apparirà in preview sul canvas
3. **Opzione B - Click:**
   - Cliccare sull'area di upload
   - Selezionare il file dal computer
4. Cliccare su "Extract Palette"
5. Attendere il processing (5-10 secondi)

**OUTPUT:**
L'applicazione restituisce:

1. **Palette Cromatica:**
   - 5-8 colori dominanti estratti
   - Ogni colore visualizzato come box colorato
   - Percentuale di distribuzione per ogni colore

2. **Informazioni Colori:**
   ```
   Colore 1:
   - HEX: #4A90E2
   - RGB: rgb(74, 144, 226)
   - HSL: hsl(210, 73%, 59%)
   - Distribuzione: 35%
   ```

3. **Analisi Cromatica:**
   - **Temperatura:** Warm / Cool
   - **Saturazione Media:** 0-100%
   - **Luminosità Media:** 0-100%
   - **Tonalità Dominante:** Blu, Rosso, Verde, etc.

4. **Grafici Visuali:**
   - Istogramma distribuzione colori
   - Grafico a torta delle percentuali
   - Scala cromatica lineare

#### 3. Modalità di Visualizzazione

**Hollywood View (Professionisti):**
```
INPUT: Toggle su "Hollywood View"
OUTPUT:
- Grafici scientifici avanzati
- Statistiche dettagliate
- Analisi spazio colore HSL/HSV
- Export palette in formati professionali
- Codici esadecimali completi
```

**Beginner View (Principianti):**
```
INPUT: Toggle su "Beginner View"
OUTPUT:
- Visualizzazione semplificata
- Colori grandi e chiari
- Nomi colori user-friendly ("Blu Oceano", "Rosso Ciliegia")
- Interfaccia intuitiva
- Descrizioni comprensibili
```

#### 4. Salvataggio Palette

**INPUT:**
- Palette estratta
- Nome palette (opzionale)
- Tag/categoria (opzionale)

**PROCESSO:**
1. Dopo l'estrazione, cliccare "Save Palette"
2. Inserire un nome descrittivo (es. "Tramonto sul Mare")
3. Aggiungere tag opzionali (es. "warm", "natura", "estate")
4. Confermare il salvataggio

**OUTPUT:**
- Palette salvata nel database
- Visibile nella dashboard personale
- Recuperabile in qualsiasi momento
- Esportabile in vari formati

#### 5. Dashboard e Statistiche

**INPUT:**
- Account loggato
- Storico palette salvate

**PROCESSO:**
1. Cliccare su "Dashboard" nella navbar
2. Visualizzare le statistiche personali

**OUTPUT:**

**Card Statistiche:**
```
📊 Total Palettes: 24
   Numero totale palette estratte

🎨 Favorite Color: #4A90E2 (Blu)
   Colore più ricorrente nelle tue palette

🌡️ Avg. Temperature: Cool
   Temperatura cromatica media delle tue palette

✅ Success Rate: 98%
   Percentuale di analisi completate con successo
```

**Galleria Palette:**
- Miniature di tutte le palette salvate
- Clic su miniatura per visualizzare dettagli
- Opzioni: Visualizza, Esporta, Elimina

#### 6. Export Palette

**INPUT:**
- Palette salvata o appena estratta
- Formato desiderato

**FORMATI DISPONIBILI:**

1. **JSON:**
```json
{
  "palette_name": "Tramonto sul Mare",
  "colors": [
    {"hex": "#FF6B6B", "rgb": [255, 107, 107], "percentage": 35},
    {"hex": "#4FACFE", "rgb": [79, 172, 254], "percentage": 28},
    {"hex": "#FFD700", "rgb": [255, 215, 0], "percentage": 20}
  ],
  "analysis": {
    "temperature": "warm",
    "avg_saturation": 75.5,
    "avg_lightness": 60.2
  }
}
```

2. **CSV:**
```csv
Color,HEX,RGB,Percentage
Color 1,#FF6B6B,"(255, 107, 107)",35%
Color 2,#4FACFE,"(79, 172, 254)",28%
Color 3,#FFD700,"(255, 215, 0)",20%
```

3. **PNG Image:**
- Immagine della palette (1000x300 px)
- Ogni colore con codice HEX
- Pronta per condivisione social

### Messaggi di Errore Comuni

| Errore | Causa | Soluzione |
|--------|-------|-----------|
| "File too large" | File > 16MB | Ridurre dimensione immagine |
| "Invalid format" | Formato non supportato | Usare JPG, PNG, WEBP, BMP |
| "No colors found" | Immagine troppo piccola | Usare immagine min 100x100 px |
| "Processing failed" | Immagine corrotta | Provare con altra immagine |
| "Login required" | Sessione scaduta | Fare nuovamente login |

## f. Conclusioni

Il mio progetto **ChromoFOMO** ha raggiunto tutti gli obiettivi che mi ero prefissato, risultando in un'applicazione web completa e funzionale che dimostra le mie competenze full stack avanzate:

### Obiettivi Raggiunti
✅ Estrazione automatica palette cromatiche da immagini  
✅ Analisi avanzata con algoritmi di clustering  
✅ Sistema autenticazione completo e sicuro  
✅ Database relazionale con storico palette  
✅ Interfaccia dual-view per diversi livelli utente  
✅ Design moderno con animazioni cinematografiche  
✅ Responsive design mobile-friendly  
✅ Ottimizzazione performance e user experience  

### Competenze Dimostrate
Ho dimostrato competenze in:
- **Backend:** Flask, SQLAlchemy, RESTful API, authentication, session management
- **Frontend:** HTML5, CSS3, JavaScript, Canvas API, responsive design, animations
- **Database:** SQLite, relational schema, ORM, queries optimization
- **Image Processing:** OpenCV, NumPy, Pillow, color space conversions, K-means clustering
- **Data Analysis:** Matplotlib, Scikit-learn, SciPy, statistical calculations
- **UX/UI Design:** User-centered design, accessibility, visual hierarchy
- **DevOps:** Virtual environments, dependencies management, version control

### Sviluppi Futuri
Ho in programma di implementare:
- Integrazione API terze parti (Unsplash, Pexels) per libreria immagini
- Export palette in formati professionali (Adobe ASE, Procreate)
- Condivisione social con palette cards generate automaticamente
- Ricerca palette per similarità cromatica
- Machine learning per suggerimenti palette complementari
- Dark mode
- Internazionalizzazione (i18n)

---

**Data Completamento:** Novembre 2025  
**Repository:** [GitHub Link]  
**Demo Live:** [URL Deployment]
