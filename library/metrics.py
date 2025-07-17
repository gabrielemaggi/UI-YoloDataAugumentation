import cv2
import numpy as np

def focus(gray):
    """
    funzione che ritorna una metrica di sharpness dell'immagine
    """
    return cv2.Laplacian(gray, cv2.CV_64F).var()


def contrast(gray, window_size=(32, 32), stride=(16, 16)):
    """
    Sima il contrasto con una sliding window e la sua deviazione standard.

    Args:
        gray (str): Path to the input image GRAYSCALE.
        window_size (tuple): Size of the local window (height, width).
        stride (tuple): Stride to move the window (y-step, x-step).

    Returns:
        contrast: mean value of the contrast between windows
    """
    h, w = gray.shape
    win_h, win_w = window_size
    step_y, step_x = stride

    contrast_map = []

    for y in range(0, h - win_h + 1, step_y):
        row = []
        for x in range(0, w - win_w + 1, step_x):
            window = gray[y:y + win_h, x:x + win_w]
            contrast = np.std(window)
            row.append(contrast)
        contrast_map.append(row)

    return np.mean(contrast_map)