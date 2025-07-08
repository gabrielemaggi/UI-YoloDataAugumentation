import cv2
import streamlit as st
import os
from glob import glob

from library.noise import add_gaussian_noise, add_salt_and_pepper_noise
from noise_data import NoiseData



# decorator che permette di aprire una nuova finestra
# di dialogo per inserire il path di output del dataset
# che contiene i disturbi
@st.dialog("Seleziona la cartella")
# metodo utilizzato per la selezione della cartella in cui
# salvare il nuovo dataset in cui è stato introdotto il
# disturbo.
def folder_selector():

    # casella testuale di input che permette di
    # inserire il path alla cartella che conterrà
    # le immagini con disturbi del dataset.
    output_path = st.text_input("Cartella di Output",
                               value=st.session_state.get('output_path', ''),
                               placeholder="/path/to/your/folder",
                               help="Inserisci il percorso della cartella per i file di output")

    # se viene premuto il pulsante per confermare
    # il percorso viene verificata la correttezza
    if st.button("Conferma Percorsi", use_container_width=True):
        valid = True

        # se il path di input non esiste valid
        # verrà settata a False e mostrato un errore
        # sotto alla casella di input.

        st.warning(output_path)

        if not os.path.exists(output_path):
            st.error("❌ La cartella di input non esiste")
            valid = False

        # se il path esiste ma non è accessibile
        # verrà settata a False e mostrato un errore
        # sotto alla casella di input.
        if not os.path.exists(output_path):
            if not os.access(os.path.dirname(output_path), os.W_OK):
                st.error("❌ Non hai i permessi per creare una cartella in questa posizione")
                valid = False
        else:
           if not os.access(output_path, os.W_OK):
                st.error("❌ Non hai i permessi di scrittura nella cartella di output")
                valid = False

        # se il path è esiste e si hanno i permesso viene
        # inserito l'output nella sessione.
        if valid:
            #st.session_state.input_path = input_path
            st.session_state.output_path = output_path
            st.success("✅ Percorsi confermati con successo!")
            return True
    return False

# inizializza una lista che conterrà tutti gli
# elementi grafici che l'utente ha selezionato
# o modificato.
if "selected" not in st.session_state:
    st.session_state.selected = []

# se show_selector non è presente in session_state
# show_selector viene impostato a False, in modo
# tale da non mostrare questo componente.
if "show_selector" not in st.session_state:
    st.session_state.show_selector = False


#############################################
#############################################
############# Colonna Destra ################
#############################################
#############################################


# viene creato un container di tipo empty
# che può essere rinizializzato ogni volta
# che viene eseguito un suo metodo.


# viene creato un container che al suo interno contiene
# il testo output e un button per andare ad applicare
# il disturbo alle immagini del dataset.

def generate_noisy_image(noise_list, column):
    noisy_file = cv2.imread(st.session_state.noisy_img)

    for noise in noise_list:

        if noise.typology == 'gaussian':

            std = noise.values[0]
            noisy_file = add_gaussian_noise(noisy_file, mean=0, std_dev=std)

        if noise.typology == 'salt_pepper':

            amount = noise.values[0]
            noisy_file = add_salt_and_pepper_noise(noisy_file, amount=amount)


    placeholder = column.empty()

    with placeholder:
        column.image(noisy_file, caption="noisy image", width=320)

with st.container():

    col1, col2 = st.columns(2)

    st.markdown("### Preview")
    preview_button = st.button("get preview", use_container_width=True)



    if preview_button:

        print(st.session_state.noise_data_list)
        generate_noisy_image(st.session_state.noise_data_list, col2)

        # dopo aver premuto il pulsante viene generato un
        # messaggio di success che avverte l'utente della
        # corretta esecuzione.
        st.success("Tutte le funzioni sono state eseguite!")

        # aggiungo la preview con il componente di github
        # devo salvare anche l'immagine che devo presentare.



#############################################
#############################################
############ Colonna sinistra ###############
#############################################
#############################################

# viene creato un menu laterale, sidebar, che
# contiene la GUI per selezionare il dataset e
# introdurre i disturbi.
with st.sidebar:

    # casella testuale di input che permette di
    # inserire il path alla cartella che contiene
    # le immagini del dataset.
    input_path = st.text_input("Cartella di Input",
                               value=st.session_state.get('input_path', ''),
                               placeholder="/path/to/your/folder",
                               help="Inserisci il percorso della cartella contenente i file di input")

    # viene controllata la correttezza del path
    # inserito.
    if input_path:

        # se non esiste viene mostrato un errore
        # sotto la casella testuale di input
        if not os.path.exists(input_path):
            st.error("❌ La cartella di input non esiste")

        # se la cartella esiste vengono create due liste,
        # la prima permette di specificare le estensioni
        # accettate, la seconda conterrà tutte le immagini
        # contenute nel path che rispettano le estensioni
        # specificate.
        else:
            image_extensions = ("*.jpg", "*.jpeg", "*.png", "*.bmp")
            image_files = []
            for ext in image_extensions:
                image_files.extend(glob(os.path.join(input_path, ext)))

            # se il path specificato non contiene immagini  o
            # contiene immagini con estensioni non supportate
            # viene mostrato un warning sotto la casella testuale.
            if not image_files:
                st.warning("⚠️ Nessuna immagine trovata nella cartella.")

            # altrimente viene confermato il caricamento
            # e viene mostrata la prima immagine caricata
            # nella colonna di destra.
            else:
                st.subheader("Immagini Caricate:")

                if len(image_files) > 0:
                    img_file = image_files[0]
                    st.session_state.noisy_img = image_files[0]
                    col1.image(img_file, caption=os.path.basename(img_file), width=320)
                    col2.image(st.session_state.noisy_img, caption="noisy image", width=320)


    # container nella sidebar che contiene lo
    # slider per selezionare la percentuale di
    # immagini del dataset a cui applicare i
    # disturbi.
    with st.container(border=True):
        st.markdown("### Seleziona Percentuale di disturbo")
        percentage_dataset_disturb = st.slider("Select a range of values", 0.0, 100.0, step=0.5)

        # mostra il valore selezionato con lo slider
        st.write("Values:", percentage_dataset_disturb)

    # container che permette di selezionare i
    # disturbi
    with st.container():

        st.session_state.noise_data_list = []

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

        noise_data_list = []

        # container che contiene due slider. Il primo che permette di
        # specificare la percentuale di immagini a cui applicare il
        # Gaussian Noise, deve essere minore o uguale alla percentuale
        # di immagini selezionate dal dataset. Il secondo slider per
        # modificare il parametro standard di deviazione del metodo
        # gaussian noise
        with st.container(border=True):
            st.markdown("### Gaussian Noise")
            st.slider("Percentuale di applicazione", 0.0, 100.0, step=0.5, key="gs_pa")
            gn_std = st.slider("Deviazione standard", 0.0, 100.0, step=0.1, key="gs_std")

            gaussian_noise_data = NoiseData("gaussian", [gn_std])
            st.session_state.noise_data_list.append(gaussian_noise_data)

        # container che contiene due slider. Il primo che permette di
        # specificare la percentuale di immagini a cui applicare il
        # Salt & Pepper noise, deve essere minore o uguale alla percentuale
        # di immagini selezionate dal dataset. Il secondo slider per modificare
        # il parametro standard di deviazione del metodo gaussian noise
        with st.container(border=True):
            st.markdown("### Salt & Pepper Noise")
            st.slider("Percentuale di applicazione", 0.0, 100.0, step=0.5, key="sp_pa")
            sp_amt = st.slider("Quantità (millesimi)", 0.0, 1.0, key="sp_std")

            salt_and_pepper_noise_data = NoiseData("salt_pepper", [sp_amt])
            st.session_state.noise_data_list.append(salt_and_pepper_noise_data)

            print(st.session_state.noise_data_list)


    with st.container(border=True):
        st.title("📁 Selettore posizione Dataset")
        if st.button("Seleziona"):
            if folder_selector():
                st.markdown("### Percorsi Confermati:")
                st.code(f"Input: {st.session_state.input_path}\nOutput: {st.session_state.output_path}")

