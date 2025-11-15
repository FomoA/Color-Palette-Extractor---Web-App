import cv2
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

def extract_palette(image_path, num_colors=5):
    """
    Ho implementato questa funzione per estrarre i colori dominanti da un'immagine.
    Uso l'algoritmo K-Means per raggruppare i pixel in cluster di colori simili.

    :param image_path: Percorso del file immagine.
    :param num_colors: Numero di colori da estrarre.
    :return: Lista di colori in formato esadecimale.
    """
    try:
        # Ho caricato l'immagine con OpenCV
        image = cv2.imread(image_path)
        if image is None:
            print(f"Errore: Impossibile caricare l'immagine da {image_path}")
            return []
        
        # Ho convertito l'immagine da BGR (formato OpenCV) a RGB (formato standard)
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        # Ho trasformato l'immagine in un array di pixel per l'analisi
        pixels = image.reshape(-1, 3)

        # Ho applicato K-Means per trovare i colori dominanti
        kmeans = KMeans(n_clusters=num_colors, n_init='auto', random_state=42)
        kmeans.fit(pixels)

        # Ho ottenuto i centroidi che rappresentano i colori principali
        colors = kmeans.cluster_centers_.astype(int)

        # Ho convertito i colori RGB in formato esadecimale (es. #FF5733)
        hex_colors = [f"#{c[0]:02x}{c[1]:02x}{c[2]:02x}" for c in colors]

        return hex_colors
    except Exception as e:
        print(f"Si è verificato un errore durante l'estrazione della palette: {e}")
        return []

def save_palette_image(colors, output_path):
    """
    Ho creato questa funzione per generare un'immagine visiva della palette.

    :param colors: Lista di colori in formato esadecimale.
    :param output_path: Percorso dove salvare l'immagine della palette.
    """
    if not colors:
        print("Nessun colore fornito per salvare l'immagine della palette.")
        return
        
    try:
        # Ho creato una figura con matplotlib
        fig, ax = plt.subplots(1, 1, figsize=(len(colors), 1), dpi=100)
        
        # Ho convertito i colori esadecimali in RGB
        rgb_colors = [[int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)] for c in colors]
        
        # Ho visualizzato i colori come una barra orizzontale
        ax.imshow([rgb_colors], aspect='auto')
        
        # Ho rimosso gli assi per un aspetto pulito
        ax.set_axis_off()
        
        # Ho salvato l'immagine della palette
        plt.savefig(output_path, bbox_inches='tight', pad_inches=0)
        plt.close()
    except Exception as e:
        print(f"Si è verificato un errore durante il salvataggio dell'immagine della palette: {e}")

if __name__ == '__main__':
    # --- Ho creato questo blocco per testare la funzione ---
    # Per eseguire questo test:
    # 1. Esegui questo script da terminale dalla cartella principale del progetto:
    #    python -m app.services

    import os

    print("Avvio del test dello script di estrazione della palette...")

    # Definisci i percorsi relativi alla posizione dello script
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    test_images_dir = os.path.join(project_root, 'test_images')
    
    # Crea una cartella per le immagini di test se non esiste
    if not os.path.exists(test_images_dir):
        os.makedirs(test_images_dir)
        print(f"Cartella di test creata: {test_images_dir}")
    
    # Crea un'immagine di esempio se non esiste
    sample_image_path = os.path.join(test_images_dir, 'sample.jpg')
    if not os.path.exists(sample_image_path):
        print("Immagine di test non trovata. Creazione di un'immagine di esempio...")
        # Crea un'immagine 100x100 con tre bande di colore (rosso, verde, blu)
        dummy_image = np.zeros((100, 100, 3), dtype=np.uint8)
        dummy_image[:, :33] = [255, 0, 0]  # Rosso
        dummy_image[:, 33:66] = [0, 255, 0] # Verde
        dummy_image[:, 66:] = [0, 0, 255]   # Blu
        # Salva l'immagine (OpenCV si aspetta BGR)
        cv2.imwrite(sample_image_path, cv2.cvtColor(dummy_image, cv2.COLOR_RGB2BGR))
        print(f"Creata immagine di test: {sample_image_path}")

    # Estrai la palette
    print(f"Estrazione della palette da '{sample_image_path}' in corso...")
    palette = extract_palette(sample_image_path, num_colors=3)
    
    if palette:
        print(f"Colori estratti: {palette}")

        # Salva l'immagine della palette
        palette_image_path = os.path.join(test_images_dir, 'palette.png')
        print(f"Salvataggio dell'immagine della palette in '{palette_image_path}'...")
        save_palette_image(palette, palette_image_path)
        print("Immagine della palette salvata con successo.")
    else:
        print("Estrazione della palette fallita.")

    print("Test completato.")
