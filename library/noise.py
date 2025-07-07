import cv2
import numpy as np
import random 


def add_gaussian_noise(image : cv2.typing.MatLike, mean=0, std_dev=25):
    """
    Questa funzione aggiunge il rumore gaussiano all'immagine, codificata in RGB o scala di grigi, specificata come
    argomento.

    :param image: l'immagine a cui applicare il rumore sotto forma di matrice.
    :param mean: media della distribuzione normale.
    :param std_dev: standard di deviazione della distribuzione normale, deve essere > 0.
    :return: una matrice numpy che rappresenta l'immagine a cui è stato aggiunto il rumore gaussiano.
    """

    # controllo sulla deviazione
    # standard
    if std_dev <= 0:
        raise ValueError("la deviazione standard deve essere maggiore di 0")

    # l'immagine viene convertita in float e normalizzata
    # per avere una migliore precisione sulla creazione
    # del rumore
    image = image.astype(np.float32) / 255.0

    # generato il rumore gaussiano secondo i parametri
    # definiti e lo aggiungo all'immagine
    gaussian_noise = np.random.normal(mean, std_dev / 255.0, image.shape)
    noisy_image = image + gaussian_noise

    # tagliamo i valori nell'intervallo 0, 255. Sfruttiamo
    # 0, 1 come intervallo perché normalizzato
    noisy_image = np.clip(noisy_image, 0, 1)

    # trasformiamo i valori dei pixel nell'intervallo
    # 0, 255 e convertiamo l'immagine nuovamente in uint8
    noisy_image = (noisy_image * 255).astype(np.uint8)

    return noisy_image

def add_salt_and_pepper_noise(image : cv2.typing.MatLike, salt_vs_pepper=0.5, amount=0.04):
    """
    Questa funzione aggiunge il rumore salt & pepper all'immagine, codificata in RGB o scala di grigi, specificata come
    argomento.

    :param image: l'immagine a cui applicare il rumore sotto forma di matrice.
    :param amount: la quantità di rumore salt & pepper da aggiungere all'immagine
    :return: una matrice numpy che rappresenta l'immagine a cui è stato aggiunto il rumore salt & pepper.
    """


    noisy_image = np.copy(image)

    # calcolo il numero di pixel che conterranno rumore
    # salt e rumore pepper
    num_salt = np.ceil(amount * image.size * salt_vs_pepper).astype(int)
    num_pepper = np.ceil(amount * image.size * (1.0 - salt_vs_pepper)).astype(int)


    # aggiungiamo il rumore ai pixel randomicamente
    # nella dimensione dell'immagine
    for _ in range(num_salt):
        i = random.randint(0, image.shape[0] - 1)
        j = random.randint(0, image.shape[1] - 1)

        # se l'immagine RGB aggiungo il pixel
        # salt a tutti e 3 i canali
        if image.ndim == 3:
            noisy_image[i, j, :] = 255
        else:  
            noisy_image[i, j] = 255

    # speculare a quanto fatto per i pixel salt ma
    # questa volta genera i pepper
    for _ in range(num_pepper):
        i = random.randint(0, image.shape[0] - 1)
        j = random.randint(0, image.shape[1] - 1)
        if image.ndim == 3:  
            noisy_image[i, j, :] = 0
        else:  
            noisy_image[i, j] = 0

    return noisy_image

'''
# PATH = '../dataset/BrainTumor/BrainTumorYolov11/train/images/1900_jpg.rf.4614348abb6afdf6a82c3165bb25f7eb.jpg'
PATH = "/home/gabriele/Pictures/brain.jpg"
original_image = cv2.imread(PATH)
# original_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)

if original_image is None:
    raise Exception("Image not loaded properly. Check the file path.")
 
noisy_sp_image = add_salt_and_pepper_noise(original_image, 0.5, 0.04)
noisy_gs_image = add_gaussian_noise(original_image, 0, 100)
 
cv2.imshow("Original Image", original_image)
cv2.imshow("Noisy Image salt and pepper", noisy_sp_image)
cv2.imshow("Noisy Image gauss", noisy_gs_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
'''
