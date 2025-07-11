"""
Description: classe per applicare il rumore gaussiano o salt & pepper ad un'immagine codificata in RGB o scala di grigi sfruttando openCV2.

Authors:
    - Gabriele Maggi
    - Nicolò Molteni
"""
from typing import Union

import cv2
import numpy as np
import random 


def add_gaussian_noise(image: cv2.typing.MatLike, mean: Union[int, float]=0, std_dev: Union[int, float]= 25) -> cv2.typing.MatLike:
    """
    Questa funzione aggiunge il rumore gaussiano all'immagine, codificata in RGB o scala di grigi, specificata come
    argomento.


    Args:
        image (cv2.typing.MatLike): L'immagine a cui applicare il rumore sotto forma di matrice.
        mean (Union[int, float], optional): media della distribuzione normale.
        std_dev (Union[int, float], optional): Standard di deviazione della distribuzione normale, deve essere > 0.

    Returns:
        (cv2.typing.MatLike) Una matrice numpy che rappresenta l'immagine a cui è stato aggiunto il rumore gaussiano.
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

def add_salt_and_pepper_noise(image : cv2.typing.MatLike, amount: float=0.4) -> cv2.typing.MatLike:
    """
    Questa funzione aggiunge il rumore salt & pepper all'immagine, codificata in RGB o scala di grigi, specificata come
    argomento.

    Args:
        image (cv2.typing.MatLike): L'immagine a cui applicare il rumore sotto forma di matrice.
        amount (float, optional): La percentuale di rumore salt & pepper da aggiungere all'immagine

    Return:
        (cv2.typing.MatLike) Una matrice numpy che rappresenta l'immagine a cui è stato aggiunto il rumore salt & pepper.
    """

    amount = amount/100
    noisy_image = np.copy(image)

    # calcolo il numero di pixel che conterranno rumore
    # salt e rumore pepper
    num_noise = np.ceil(amount * image.size * 0.5).astype(int)

    # aggiungiamo il rumore ai pixel randomicamente
    # nella dimensione dell'immagine
    for _ in range(num_noise):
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
    for _ in range(num_noise):
        i = random.randint(0, image.shape[0] - 1)
        j = random.randint(0, image.shape[1] - 1)
        if image.ndim == 3:  
            noisy_image[i, j, :] = 0
        else:  
            noisy_image[i, j] = 0

    return noisy_image


