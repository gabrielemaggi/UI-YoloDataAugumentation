import cv2
import numpy as np
from library.geometric import *

def draw_polygon_on_image(image, lines, output_path):
    """
    Draws polygons from a label file onto an image.
    The label file contains normalized coordinates (0-1) which are converted to pixel values.

    Parameters:
    - image_path (str): Path to the input image.
    - label_path (str): Path to the label file.
    - output_path (str): Path to save the annotated image.
    """

    # Load the image

    if image is None:
        print(f"Error: Unable to load image from {image_path}")
        return

    img_height, img_width = image.shape[:2]

    for line in lines:
        line = line.strip()
        if not line:
            continue

        parts = line.split()
        class_id = parts[0]
        norm_coords = list(map(float, parts[1:]))

        # Ensure even number of coordinates (x, y pairs)
        if len(norm_coords) % 2 != 0:
            print(f"Skipping line: '{line}' — invalid number of coordinates.")
            continue

        # Convert normalized coords to pixel values
        points = []
        for i in range(0, len(norm_coords), 2):
            x_norm = norm_coords[i]
            y_norm = norm_coords[i + 1]
            x_pixel = int(x_norm * img_width)
            y_pixel = int(y_norm * img_height)
            points.append((x_pixel, y_pixel))

        # At least 3 points needed for polygon
        if len(points) < 3:
            print(f"Skipping line: '{line}' — less than 3 points.")
            continue

        pts_array = np.array(points, dtype=np.int32).reshape((-1, 1, 2))

        # Draw polygon
        cv2.polylines(
            image,
            [pts_array],
            isClosed=True,
            color=(0, 255, 0),  # Green
            thickness=2
        )

    # Save result
    cv2.imshow('image:', image)
    cv2.waitKey(0)
    print(f"Annotated image saved to: {output_path}")


# Example usage with placeholder paths
if __name__ == "__main__":
    image_path = "/run/media/gabriele/discone/Files/Magistrale/ArchitettureDati/src/dataset/BrainTumor/BrainTumorYolov11/train/images/1_jpg.rf.eee6547c09d13001fff4a45c380115aa.jpg"
    label_path = "/run/media/gabriele/discone/Files/Magistrale/ArchitettureDati/src/dataset/BrainTumor/BrainTumorYolov11/train/labels/1_jpg.rf.eee6547c09d13001fff4a45c380115aa.txt"
    output_path = "./annotated_image.jpg"
    image = cv2.imread(image_path)
    try:
        with open(label_path, 'r') as f:
            labels = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File not found at {label_path}")
        exit()

    rotated_image, rotated_label = rotate_image_and_label(image, labels, 478)
    print(rotated_label)
    draw_polygon_on_image(rotated_image, rotated_label, output_path)