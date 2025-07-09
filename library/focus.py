import cv2
import numpy as np

def apply_motion_blur(image, ksize=15, angle=45):
    """
    Funzione per simulare un defocus dovuto al movimento
    Args:
        ksize: controlla la quantità di movimento
        angle: controlla la direzione del movimento
    """
    kernel = np.zeros((ksize, ksize))
    kernel[ksize//2, :] = np.ones(ksize)
    kernel = kernel / ksize
    if angle != 0:
        center = (ksize//2, ksize//2)
        m = cv2.getRotationMatrix2D(center, angle, 1.0)
        kernel = cv2.warpAffine(kernel, m, (ksize, ksize)) # Ruota il kernel data la matrice di rotazione
    return cv2.filter2D(image, -1, kernel)

def apply_focus_blur(image, blur_kernel=(31, 31), sigma=0):
    """
    Funzione che simula un mancato focus
    Args:
        blur_kernel: tupla dispari controlla la grandezza del filtro gaussiano
        sigma: numero float che ne definisce la forza
    """
    blurred = cv2.GaussianBlur(image, blur_kernel, sigma)
    return blurred
