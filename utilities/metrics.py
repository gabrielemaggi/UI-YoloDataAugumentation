from typing import Tuple

import cv2
import numpy as np
from numpy import floating


def focus(image: cv2.typing.MatLike) -> float:
    """
    Calcola la nitidezza dell'immagine.

    Args:
        image: l'immagine di cui calcolare la nitidezza.

    Returns:
        la varianza del filtro Laplaciano.
    """
    return cv2.Laplacian(image, cv2.CV_64F).var()


def contrast(image: cv2.typing.MatLike, window_size: Tuple[int, int] = (32, 32),
             stride: Tuple[int, int] = (16, 16)) -> floating:
    """
    Stima il contrasto con una sliding window e la sua deviazione standard.

    Args:
        image: l'immagine di cui calcolare il contrasto.
        window_size: dimensione della sliding window (altezza, larghezza).
        stride: quantità di spostamento della sliding window (y-step, x-step).

    Returns:
        il valore medio del contrasto di ogni finestra.
    """
    h, w = image.shape
    win_h, win_w = window_size
    step_y, step_x = stride

    contrast_map = []

    for y in range(0, h - win_h + 1, step_y):
        row = []
        for x in range(0, w - win_w + 1, step_x):
            window = image[y:y + win_h, x:x + win_w]
            contrast = np.std(window)
            row.append(contrast)
        contrast_map.append(row)

    return np.mean(contrast_map)