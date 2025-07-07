import streamlit as st
import os
from glob import glob

@st.dialog("Seleziona la cartella")
def folder_selector():
    output_path = st.text_input("Cartella di Output",
                               value=st.session_state.get('output_path', ''),
                               placeholder="/path/to/your/folder",
                               help="Inserisci il percorso della cartella per i file di output")
    if st.button("Conferma Percorsi", use_container_width=True):
        valid = True
        if not os.path.exists(input_path):
            st.error("❌ La cartella di input non esiste")
            valid = False
        if not os.path.exists(output_path):
            if not os.access(os.path.dirname(output_path), os.W_OK):
                st.error("❌ Non hai i permessi per creare una cartella in questa posizione")
                valid = False
        else:
            if not os.access(output_path, os.W_OK):
                st.error("❌ Non hai i permessi di scrittura nella cartella di output")
                valid = False
        if valid:
            st.session_state.input_path = input_path
            st.session_state.output_path = output_path
            st.success("✅ Percorsi confermati con successo!")
            return True
    return False

# Funzioni disponibili
#ALL_FUNCTIONS = {
#    "Funzione A": lambda: st.info("Hai selezionato Funzione A"),
#    "Funzione B": lambda: st.success("Hai selezionato Funzione B"),
#    "Funzione C": lambda: st.warning("Hai selezionato Funzione C"),
#    "Funzione D": lambda: st.error("Hai selezionato Funzione D"),
#}

# Inizializza sessione
if "selected" not in st.session_state:
    st.session_state.selected = []

if "show_selector" not in st.session_state:
    st.session_state.show_selector = False


# Layout principale: colonna sinistra (selezione) + colonna destra (output)
# col1, col2 = st.columns([1, 3], gap="large")



st.markdown("### Output")
if st.button("Esegui Tutto", use_container_width=True):
    st.success("Tutte le funzioni sono state eseguite!")

placeholder = st.empty()



# COLONNA SINISTRA – selezione disturbi
with st.sidebar:
    input_path = st.text_input("Cartella di Input",
                               value=st.session_state.get('input_path', ''),
                               placeholder="/path/to/your/folder",
                               help="Inserisci il percorso della cartella contenente i file di input")

    if input_path:
        if not os.path.exists(input_path):
            st.error("❌ La cartella di input non esiste")
        else:
            image_extensions = ("*.jpg", "*.jpeg", "*.png", "*.bmp")
            image_files = []
            for ext in image_extensions:
                image_files.extend(glob(os.path.join(input_path, ext)))

            if not image_files:
                st.warning("⚠️ Nessuna immagine trovata nella cartella.")
            else:
                st.subheader("Immagini Caricate:")
                for img_file in image_files:
                    placeholder.image(img_file, caption=os.path.basename(img_file), width=200)
                    break # Da sistemare con un random

    with st.container(border=True):
        st.markdown("### Seleziona Percentuale di disturbo")
        percentage_dataset_disturb = st.slider("Select a range of values", 0.0, 100.0, step=0.5)
        st.write("Values:", percentage_dataset_disturb)

    with st.container():
        st.markdown("### Seleziona Disturbi")
        #available = [f for f in ALL_FUNCTIONS if f not in st.session_state.selected]
        #scelta = st.selectbox("Scegli un disturbo", available, key="scelta")
        #if st.button("Conferma", key="conferma_btn", use_container_width=True):
        #    st.session_state.selected.append(scelta)
        #    st.session_state.show_selector = False
        #    st.rerun()  # Updated from experimental_rerun

        # for f in st.session_state.selected:
            # st.markdown(f"#### {f}")
            # st.radio(f"Opzioni per {f}", ["Opzione 1", "Opzione 2", "Opzione 3"], key=f)

        with st.container(border=True):
            st.markdown("### Gaussian Noise")
            st.slider("Percentuale di appliciazione", 0.0, 100.0, step=0.5, key="gs_pa")
            st.slider("Deviazione standard", 0.0, 100.0, step=0.1, key="gs_std")
        with st.container(border=True):
            st.markdown("### Gaussian Noise")
            st.slider("Percentuale di appliciazione", 0.0, 100.0, step=0.5, key="sp_pa")
            st.slider("Quantità (centesimi)", 0.0, 1.0, key="sp_std")



    with st.container(border=True):
        st.title("📁 Selettore posizione Dataset")
        if st.button("Seleziona"):
            if folder_selector():
                st.markdown("### Percorsi Confermati:")
                st.code(f"Input: {st.session_state.input_path}\nOutput: {st.session_state.output_path}")

