from app import create_app
import os
import shutil
import sys

# Ho creato l'istanza dell'applicazione Flask
app = create_app()

if __name__ == "__main__":
    # Ho usato questo controllo per evitare il reset durante il reload automatico di Flask
    # WERKZEUG_RUN_MAIN viene settata solo durante il restart automatico del debugger
    if os.environ.get('WERKZEUG_RUN_MAIN') != 'true':
        # Ho costruito il percorso assoluto del file database
        db_path = os.path.join(os.path.dirname(__file__), 'app.db')
        
        # Ho implementato il reset del database ad ogni avvio per facilitare i test
        if os.path.exists(db_path):
            os.remove(db_path)
            print("Database resettato!")
        
        # Ho cancellato anche le immagini caricate per partire sempre pulito
        uploads_path = os.path.join(os.path.dirname(__file__), 'uploads')
        if os.path.exists(uploads_path):
            shutil.rmtree(uploads_path)  # Rimuovo l'intera cartella
            os.makedirs(uploads_path)     # La ricreo vuota
            print("Cartella uploads pulita!")
        
        # Ho creato il database vuoto con tutte le tabelle definite nei models
        with app.app_context():
            from app import db
            db.create_all()
            print("Nuovo database creato!")
        
        print("\n✅ App pronta! Database pulito per una nuova sessione.\n")
    # Ho avviato il server Flask in modalità debug per vedere gli errori
    app.run(debug=True)
