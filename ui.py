from glob import glob

import streamlit as st
import os
from utilities.noise_data import NoiseData
from utilities.services import Services
import pandas as pd
from utilities.show_labels import *

from utilities.show_labels import plot_label


# decorator che permette di aprire una nuova finestra
# di dialogo per inserire il path di output del dataset
# che contiene i disturbi
# metodo utilizzato per la selezione della cartella in cui
# salvare il nuovo dataset in cui è stato introdotto il
# disturbo.
@st.dialog("Seleziona la cartella")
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

        # se il path esiste ma non è accessibile
        # verrà settata a False e mostrato un errore
        # sotto alla casella di input.
        if not os.path.exists(output_path):
            if not os.access(os.path.dirname(output_path), os.W_OK):
                st.error("Non hai i permessi per creare una cartella in questa posizione", icon="❌")
                valid = False
        else:
            if not os.access(output_path, os.W_OK):
                st.error("Non hai i permessi di scrittura nella cartella di output", icon="❌")
                valid = False

        # se il path è esiste e si hanno i permesso viene
        # inserito l'output nella sessione.
        if valid:
            st.session_state.output_path = output_path
            st.success("Percorsi confermati con successo!", icon="✅")
            # st.code(f"Input: {st.session_state.input}\nOutput: {st.session_state.output_path}")
            print("Avvio")
            s = Services(st.session_state.input, st.session_state.output_path, st.session_state.perc_tot)
            s.apply_distortion(st.session_state.noise_data_list)
            st.toast('Your edited dataset was saved!', icon='😍')
            print("Terminato")
        st.rerun()




def display_metrics(metrics, placeholder):
        if not metrics["metrics_image"] or not metrics["metrics_image_d"]:
            placeholder.warning("Nessuna metrica disponibile.")
            return

        orig = metrics["metrics_image"][0]
        dist = metrics["metrics_image_d"][0]

        placeholder.title("Confronto distorsioni immagine")
        placeholder.subheader("Summary metriche:")

        col11, col12 = placeholder.columns(2)
        with col11:
            col11.metric(
                label="Contrasto originale (Mean Std)",
                value=f"{orig['mean_contrast_std']:.2f}"
            )
            col11.metric(
                label="Sharpness originale (Laplacian Var)",
                value=f"{orig['blurriness_laplacian_var']:.2f}"
            )

        with col12:
            contrast_delta = dist['mean_contrast_std'] - orig['mean_contrast_std']
            blur_delta = dist['blurriness_laplacian_var'] - orig['blurriness_laplacian_var']

            col12.metric(
                label="Contrasto applicate le distorsioni (Mean Std)",
                value=f"{dist['mean_contrast_std']:.2f}",
                delta=f"{contrast_delta:.2f}"
            )
            col12.metric(
                label="Distorted Sharpness (Laplacian Var)",
                value=f"{dist['blurriness_laplacian_var']:.2f}",
                delta=f"{blur_delta:.2f}"
            )




@st.dialog("Impossibile eseguire la preview")
def value_error(msg: str):
    st.markdown(msg)

@st.dialog("Impossibile caricare le immagini")
def index_error(msg: str):
    st.markdown(msg)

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

if "folder_selected" not in st.session_state:
    st.session_state.folder_selected = False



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
def generate_noisy_image(noise_list, imph, noiseph, placeh_metric):
    try:
        s = Services(st.session_state.input, 'dataset/distorted/', 0.5, seed=False)

        image, image_noisy, label, label_noisy, metrics = s.preview(noise_list)

        if st.session_state.show_label_on_preview:
            image = plot_label(image, label)
            image_noisy = plot_label(image_noisy, label_noisy)

        imph.image(image, caption="image")
        noiseph.image(image_noisy, caption="noisy image (Peggior scenario)")
        display_metrics(metrics, placeh_metric)

    except (ValueError, IndexError) as e:
        if isinstance(e, ValueError):
            value_error("### errore nei parametri dei disturbi, impossibile eseguire la preview.")
        else:
            index_error("specificare un path da cui caricare le immagini")


sx_container = st.container()


with sx_container:
    col1, col2 = st.columns(2)
    st.markdown("### Preview")
    original_image = col1.empty()
    processed_image = col2.empty()
    preview_met = st.empty()

    preview_button = st.button("get preview", use_container_width=True)
    toggle_label = st.toggle("### Show Label", key="toggle_label",
                             help="Toggle the label")
    if toggle_label:
        st.session_state.show_label_on_preview = True
    else:
        st.session_state.show_label_on_preview = False

    if preview_button:
        # print(st.session_state.noise_data_list)
        generate_noisy_image(st.session_state.noise_data_list, original_image, processed_image, preview_met)
        st.balloons()
        # dopo aver premuto il pulsante viene generato un
        # messaggio di success che avverte l'utente della
        # corretta esecuzione.
        st.success("Tutte le funzioni sono state eseguite!")
        # aggiungo la preview con il componente di github
        # devo salvare anche l'immagine che devo presentare.
with sx_container:
    metrics_placeholder = st.empty()


#############################################
#############################################
############ Colonna sinistra ###############
#############################################
#############################################

# viene creato un menu laterale, sidebar, che
# contiene la GUI per selezionare il dataset e
# introdurre i disturbi.
with st.sidebar:
    st.session_state.input = []
    # casella testuale di input che permette di
    # inserire il path alla cartella che contiene
    # le immagini del dataset.
    with st.form(key="form_input_path", border=False):
        input_path = st.text_input("Cartella di Input",
                                   value=st.session_state.get('input_path', ''),
                                   placeholder="/path/to/your/folder",
                                   help="Inserisci il percorso della cartella contenente i file di input")
        st.form_submit_button("Conferma percorso")

        # viene controllata la correttezza del path
        # inserito.
        if input_path:

            # se non esiste viene mostrato un errore
            # sotto la casella testuale di input
            if not os.path.exists(input_path):
                st.error("La cartella di input non esiste", icon="❌")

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
                    st.warning("Nessuna immagine trovata nella cartella.", icon="⚠️")

                # altrimente viene confermato il caricamento
                # e viene mostrata la prima immagine caricata
                # nella colonna di destra.
                else:
                    st.session_state.input = image_files

                    st.subheader("Immagini Caricate:")
                    # if len(image_files) > 0:
                    # img_file = image_files[0]
                    # st.session_state.noisy_img = image_files[0]

                    # col1.image(img_file, caption=os.path.basename(img_file))
                    # col2.image(st.session_state.noisy_img, caption="noisy image", width=320)

    # container nella sidebar che contiene lo
    # slider per selezionare la percentuale di
    # immagini del dataset a cui applicare i
    # disturbi.
    with st.container(border=True):
        st.markdown("### Seleziona Percentuale di disturbo")
        percentage_dataset_disturb = st.slider("Select a range of values", 0.0, 100.0, step=0.5)
        st.session_state.perc_tot = percentage_dataset_disturb
        st.write("Values:", percentage_dataset_disturb)

    # container che permette di selezionare i disturbi
    with st.container():
        st.session_state.noise_data_list = []

        st.markdown("### Seleziona Disturbi")
        # available = [f for f in ALL_FUNCTIONS if f not in st.session_state.selected]
        # scelta = st.selectbox("Scegli un disturbo", available, key="scelta")
        # if st.button("Conferma", key="conferma_btn", use_container_width=True):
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
            gaussian_noise = st.toggle("### Gaussian Noise", key="toggle_gs",
                                       help="Toggle the application of Gaussian Noise")
            if gaussian_noise:
                gn_std = st.slider("MAX: Deviazione standard", 0.1, 100.0, step=0.1, key="gs_std")
                gaussian_noise_data = NoiseData("gaussian", [gn_std], 4)
                st.session_state.noise_data_list.append(gaussian_noise_data)

        # container che contiene due slider. Il primo che permette di
        # specificare la percentuale di immagini a cui applicare il
        # Salt & Pepper noise, deve essere minore o uguale alla percentuale
        # di immagini selezionate dal dataset. Il secondo slider per modificare
        # il parametro standard di deviazione del metodo gaussian noise
        with st.container(border=True):
            salt_pepper = st.toggle("### Salt & Pepper Noise", key="toggle_sp",
                                    help="Toggle the application of Salt Pepper")
            if salt_pepper:
                sp_amt = st.slider("Quantità MAX (millesimi)", 0.0, 1.0, key="sp_std")
                salt_and_pepper_noise_data = NoiseData("salt_pepper", [sp_amt], 5)
                st.session_state.noise_data_list.append(salt_and_pepper_noise_data)

        with st.container(border=True):
            gauss_blur = st.toggle("### Focus Blur", key="toggle_gaussblur",
                                   help="Toggle the application of Gaussian Blur")
            if gauss_blur:
                sigma_gb = st.slider("Sigma MAX", 0.1, 50.0, step=0.1, key="sigma_gb")
                gaussian_blur_noise_data = NoiseData("focus_blur", [sigma_gb], 2)
                st.session_state.noise_data_list.append(gaussian_blur_noise_data)

        with st.container(border=True):
            motion_blur = st.toggle("### Motion Blur", key="toggle_fb", help="Toggle the application of Motion Blur")
            if motion_blur:
                kernel = st.slider("Quantità di movimento MAX", 1, 199, step=2, key="kernel")
                motion_blur_noise_data = NoiseData("motion_blur", [kernel], 3)
                st.session_state.noise_data_list.append(motion_blur_noise_data)

        with st.container(border=True):
            lightness = st.toggle("### Lightness", key="toggle_ln", help="Toggle the application of Lightness")
            if lightness:
                values = st.slider("Quantità Lightness MIN - MAX", 0, 255, (25, 200), key="values")
                # st.write('Values:', values)
                lightness_noise_data = NoiseData("lightness", values, 1)
                st.session_state.noise_data_list.append(lightness_noise_data)

        with st.container(border=True):
            geometric = st.toggle("### Geometric", key="toggle_gm", help="Toggle the application of geometric")
            if geometric:
                angle = st.slider("Angolo MAX", 0, 360, key="angle")
                geometric_noise_data = NoiseData("geometric", [angle], 6)
                st.session_state.noise_data_list.append(geometric_noise_data)

    with st.form(border=True, clear_on_submit=True, enter_to_submit=False, key="create_dataset"):
        ###
        st.title("📁 Selettore posizione Dataset")
        # casella testuale di input che permette di
        # inserire il path alla cartella che conterrà
        # le immagini con disturbi del dataset.
        output_path = st.text_input("Cartella di Output",
                                    placeholder="/path/to/your/folder",
                                    help="Inserisci il percorso della cartella per i file di output")

        # se viene premuto il pulsante per confermare
        # il percorso viene verificata la correttezza
        create_dataset_btn = st.form_submit_button("Crea dataset", use_container_width=True)

        if create_dataset_btn:
            valid = True

            # se il path esiste ma non è accessibile
            # verrà settata a False e mostrato un errore
            # sotto alla casella di input.
            if not os.path.exists(output_path):
                if not os.access(os.path.dirname(output_path), os.W_OK):
                    st.error("Non hai i permessi per creare una cartella in questa posizione", icon="❌")
                    valid = False
            else:
                if not os.access(output_path, os.W_OK):
                    st.error("Non hai i permessi di scrittura nella cartella di output", icon="❌")
                    valid = False

            print(len(st.session_state.input))

            if len(st.session_state.input) == 0:
                st.error("Specificare il path della cartella di input")
                valid = False

            # se il path è esiste e si hanno i permesso viene
            # inserito l'output nella sessione.
            if valid:
                if not output_path.endswith('/'):
                    output_path += '/'

                st.session_state.output_path = output_path
                st.success("Creazione dataset!", icon="⚠️")
                # st.code(f"Input: {st.session_state.input}\nOutput: {st.session_state.output_path}")
                print("Avvio")

                s = Services(st.session_state.input, st.session_state.output_path, st.session_state.perc_tot / 100)

                with st.spinner("Wait for it...", show_time=True):
                    directory_already_exists = False

                    try:
                        s.make_directory()
                    except FileExistsError:
                        st.warning("Directory già esistente", icon="❌")
                        directory_already_exists = True

                    # aggiunge i file di yolo se e solo se non ci sono
                    # cartelle e file con lo stesso nome nella directory.
                    # se si vogliono sovrascrivere va specificato in services
                    # __copy_yolo_dir
                    if not directory_already_exists:
                        try:
                            s.apply_distortion(st.session_state.noise_data_list)
                            display_metrics(s.metrics, metrics_placeholder)

                            st.toast('Your edited dataset was saved!', icon='😍')

                            st.success("Dataset creato con successo!", icon="✅")
                        except ValueError:
                            value_error("### errore nei parametri dei disturbi, impossibile creare il dataset.")
                            #TODO eliminare la directory appena creata


                print("Terminato")

        # if st.button("Seleziona"):
        #   folder_selector()
