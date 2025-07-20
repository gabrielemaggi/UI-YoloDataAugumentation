# Ui Yolo Dataset

# Progetto Architetture Dati — Analisi di Robustezza su YOLOv11

Questo progetto analizza l'effetto della qualità del dataset sulle performance di un modello di riconoscimento
immagini (object detection) basato su YOLOv11n. Include:

- una libreria Python per applicare distorsioni su immagini (rumore, blur, contrasto, rotazioni);
- una GUI sviluppata con Streamlit per modificare dataset e visualizzare anteprime;
- uno studio sperimentale con YOLOv11n su immagini mediche MRI;
- metriche di valutazione automatizzate (mAP, recall, precision, loss).

## Documentazione

Una descrizione dettagliata del progetto è visualizzabile all'interno della documentazione [Doc](https://ui-yolo-dataset-58cc6e.gitlab.io/) 
oppure si può trovare all'interno della cartella ```docs```, sempre all'interno di
quest'ultima nella directory ```docs/build/html``` è presente un file ```index.html``` che permette di visualizzare tutta la
documentazione relativa al codice. Una relazione del progetto è visibile all'interno della cartella ```Relazione```.


## Autori

- **Gabriele Maggi** — 886197
- **Nicolò Molteni** — 933190

Corso di Laurea Magistrale in Informatica  
Università degli Studi di Milano-Bicocca  
A.A. 2024-2025

---

## Setup del progetto

### 1. Clona la repository

Dopo aver creato una directory spostarsi al suo interno per clonare la repository.

```bash

cd existing_repo
git remote add origin https://gitlab.com/g.maggi24/ui-yolo-dataset.git
git branch -M main
git push -uf origin main
```

### 2. Setup del virtual environmnet

Aprire la directory del progetto nel terminale ed eseguire:

```bash
    python3 -m venv venv
    source venv/bin/activate       # Linux/macOS
    venv\Scripts\activate.bat      # Windows
```

### 3. Installa le dependencies

Dopo aver attivato il virtual environment è possibile installare le dependencies.

```bash
    pip install --upgrade pip
    pip install -r requirements.txt
```  

## Dataset

Dataset
utilizzato: [Brain Tumor MRI Dataset](https://www.kaggle.com/datasets/pkdarabi/medical-image-dataset-brain-tumor-detection):
che contiene immagini cerebrali provenienti da risonanze magnetiche. Le immagini appartengono a 4 categorie: Glioma,
Meningioma, Tumore Pituitario, No Tumor.

# Run

Aprire un terminale nella stessa schermata della directory in cui è stata clonata la repository ed eseguire

```bash
    streamlit run ui.py
```  

In questo modo verrà aperta la GUI realizzata per inserire i disturbi all'interno del dataset. L'esecuzione di YOLO
viene effettuata solo dopo aver eseguito il comando. È importante modificare il file di script specificando i percorsi
dei dataset e i successivi parametri in modo corretto.

```bash
    python3 yolo_training_script.py
```  

---

## License

For open source projects, say how it is licensed.