from typing import Union

import numpy as np
import cv2

"""
    Questo modulo implementa la rotazione di un'immagine sfruttando openCV2.
"""

def rotate_image_and_label(image: cv2.typing.MatLike, labels: Union[list[str], str], angle: float) -> (
        cv2.typing.MatLike, Union[list[str], str]):
    parts = labels[0].strip().split()
    coords = list(map(float, parts[1:]))
    if len(coords) == 4:
        return rotate_image_and_label_bb(image, labels, angle)
    else:
        return rotate_image_and_label_poly(image,labels, angle)

def rotate_image_and_label_bb(image: cv2.typing.MatLike, labels: Union[list[str], str], angle: float) -> (
        cv2.typing.MatLike, Union[list[str], str]):
    """
    Ruota le immagini di un angolo casuale e la rispettiva label.
    Il metodo si aspetta label normalizzate (0.0 to 1.0) e poligonali.

    Parameters:
        image: immagine di input.
        labels: lista di label in questo formato:
                              "<class> <x1> <y1> <x2> <y2> ..."
        angle: angolo di rotazione.

    Returns: una tupla che contiene l'immagine e la/le label ruotate.
    """
    # Cerco parametri rotazione
    (h, w) = image.shape[:2]
    center = (w // 2, h // 2)
    rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)  # Matrice di rotazione
    # Applico all'immagine la matrice
    rotated_image = cv2.warpAffine(image, rotation_matrix, (w, h))

    # Ruoto le possibili label
    rotated_labels = []
    for label in labels:
        parts = label.strip().split()
        if not parts:
            continue
        class_id = parts[0]
        coords = list(map(float, parts[1:]))

        x_n, y_n, w_n, h_n = coords

        x = x_n * w
        y = y_n * h

        x_new_pixel = rotation_matrix[0, 0] * x + rotation_matrix[0, 1] * y + rotation_matrix[0, 2]
        y_new_pixel = rotation_matrix[1, 0] * x + rotation_matrix[1, 1] * y + rotation_matrix[1, 2]

        x_new = x_new_pixel / w
        y_new = y_new_pixel / h



        rotated_label = [class_id] + list(map(str, [x_new, y_new, w_n, h_n]))
        rotated_labels.append(' '.join(rotated_label))

    return rotated_image, rotated_labels



def rotate_image_and_label_poly(image: cv2.typing.MatLike, labels: Union[list[str], str], angle: float) -> (
        cv2.typing.MatLike, Union[list[str], str]):
    """
    Ruota le immagini di un angolo casuale e la rispettiva label.
    Il metodo si aspetta label normalizzate (0.0 to 1.0) e poligonali.

    Parameters:
        image: immagine di input.
        labels: lista di label in questo formato:
                              "<class> <x1> <y1> <x2> <y2> ..."
        angle: angolo di rotazione.

    Returns: una tupla che contiene l'immagine e la/le label ruotate.
    """
    # Cerco parametri rotazione
    (h, w) = image.shape[:2]
    center = (w // 2, h // 2)
    rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)  # Matrice di rotazione
    # Applico all'immagine la matrice
    rotated_image = cv2.warpAffine(image, rotation_matrix, (w, h))

    # Ruoto le possibili label
    rotated_labels = []
    for label in labels:
        parts = label.strip().split()
        if not parts:
            continue
        class_id = parts[0]
        coords = list(map(float, parts[1:]))

        # Convert normalized coordinates to pixel coordinates
        x_coords = [coords[i] * w for i in range(0, len(coords), 2)]
        y_coords = [coords[i + 1] * h for i in range(0, len(coords), 2)]

        # Applico rotazione a ogni coppia di coordinate
        rotated_coords = []
        for x, y in zip(x_coords, y_coords):
            # Applico matrice di rotazione alle coordinate della label in modo da ottenere la stessa rotazione
            # dell'immagine
            x_new_pixel = rotation_matrix[0, 0] * x + rotation_matrix[0, 1] * y + rotation_matrix[0, 2]
            y_new_pixel = rotation_matrix[1, 0] * x + rotation_matrix[1, 1] * y + rotation_matrix[1, 2]

            # Rinormalizzo i punti
            x_new = x_new_pixel / w
            y_new = y_new_pixel / h

            rotated_coords.extend([x_new, y_new])

        rotated_label = [class_id] + list(map(str, rotated_coords))
        rotated_labels.append(' '.join(rotated_label))

    return rotated_image, rotated_labels

