"""
Description: classe per applicare un disturbo di sfocatura dovuta al movimento o alla messa a fuoco, ad un'immagine codificata in RGB o scala di grigi sfruttando openCV2.

Authors:
    - Gabriele Maggi
    - Nicolò Molteni
"""
import cv2
import numpy as np

def apply_motion_blur(image : cv2.typing.MatLike, ksize: int=15, angle: float=45) -> cv2.typing.MatLike:
    """
    Funzione che simula un defocus dovuto al movimento.

    Args:
        image (cv2.typing.MatLike): L'immagine a cui applicare il rumore sotto forma di matrice.
        ksize (int, optional): Controlla la quantità di movimento.
        angle (float, optional): Controlla la direzione del movimento.

    Returns: (cv2.typing.MatLike) L'immagine a cui è stato applicato il motion blur.
    """

    if ksize < 0:
        raise ValueError("ksize deve essere maggiore di 0")

    if not -360.0 <= angle <= 360:
        raise ValueError("angle deve essere compreso tra -360.0° e 360.0°")

    kernel = np.zeros((ksize, ksize))
    kernel[ksize//2, :] = np.ones(ksize)
    kernel = kernel / ksize
    if angle != 0:
        center = (ksize//2, ksize//2)
        m = cv2.getRotationMatrix2D(center, angle, 1.0)
        kernel = cv2.warpAffine(kernel, m, (ksize, ksize)) # Ruota il kernel data la matrice di rotazione
    return cv2.filter2D(image, -1, kernel)

def apply_focus_blur(image : cv2.typing.MatLike, blur_kernel: tuple[int, int]=(31, 31), sigma: float=0.0) -> cv2.typing.MatLike :
    """
    Funzione che simula un mancato focus dello scatto.

    Args:
        image (cv2.typing.MatLike): L'immagine a cui applicare il rumore sotto forma di matrice.
        blur_kernel (tuple[int, int], optional): Tupla che contiene due numeri dispari, controlla la grandezza del filtro gaussiano.
        sigma (float, optional): Numero che definisce la forza del defocus.

    Returns:
        (cv2.typing.MatLike) una matrice numpy che rappresenta l'immagine a cui è stato aggiunto il focus blur.
    """

    if len(blur_kernel) != 2:
        raise ValueError("Il blur_kernel può essere solamente bidimensionale.")

    if (blur_kernel[0] % 2) == 0 or (blur_kernel[1] % 2) == 0:
        raise ValueError("Il blur_kernel deve essere definito mediante una tupla che contiene interi dispari dispari.")

    if sigma < 0.0:
        raise ValueError("sigma deve essere un numero maggiore o uguale di 0.")

    blurred = cv2.GaussianBlur(image, blur_kernel, sigma)
    return blurred
