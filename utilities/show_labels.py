from disturbs.geometric import *

def draw_polygon_on_image(image, lines ):
    """
    Draws polygons from a label file onto an image.
    The label file contains normalized coordinates (0-1) which are converted to pixel values.

    Parameters:
    - image_path (str): Path to the input image.
    - label_path (str): Path to the label file.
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


def plot_bounding_boxes(image, labels, class_names=None, color=(0, 255, 0), thickness=2):
    """
    Plots bounding boxes on the image from labels in (class, center_x, center_y, h, w) format.

    Args:
        image (np.array): Image array (H, W, C), BGR or RGB.
        labels (list or str): List of label strings or path to label file.
        class_names (list or None): List of class names (optional).
        color (tuple): Color of the bounding box.
        thickness (int): Thickness of the bounding box lines.

    Returns:
        np.array: Image with bounding boxes drawn.
    """
    h, w = image.shape[:2]

    if isinstance(labels, str):
        with open(labels, 'r') as f:
            label_lines = f.readlines()
    else:
        label_lines = labels

    for line in label_lines:
        parts = line.strip().split()
        if not parts:
            continue
        class_id = int(parts[0])
        cx, cy, bbox_w, bbox_h = map(float, parts[1:])

        # Convert from normalized to absolute coordinates
        x1 = int((cx - bbox_w / 2) * w)
        y1 = int((cy - bbox_h / 2) * h)
        x2 = int((cx + bbox_w / 2) * w)
        y2 = int((cy + bbox_h / 2) * h)

        # Draw bounding box
        cv2.rectangle(image, (x1, y1), (x2, y2), color, thickness)

        # Optional: Draw class label
        if class_names:
            label = class_names[class_id]
            font = cv2.FONT_HERSHEY_SIMPLEX
            font_scale = 0.5
            font_thickness = 1

            # Get text size
            (text_width, text_height), _ = cv2.getTextSize(label, font, font_scale, font_thickness)

            # Background for text
            cv2.rectangle(image, (x1, y1 - 20), (x1 + text_width, y1), color, -1)
            cv2.putText(image, label, (x1, y1 - 5), font, font_scale, (255, 255, 255), font_thickness)

    return image



# Example usage with placeholder paths
if __name__ == "__main__":
    image_path = "/run/media/gabriele/discone/Files/Magistrale/ArchitettureDati/src/dataset/BrainTumor/BrainTumorYolov11/train/images/11_jpg.rf.95ffcf536dcb82ba8513241de50e17d6.jpg"
    label_path = "/run/media/gabriele/discone/Files/Magistrale/ArchitettureDati/src/dataset/BrainTumor/BrainTumorYolov11/train/labels/11_jpg.rf.95ffcf536dcb82ba8513241de50e17d6.txt"

    image = cv2.imread(image_path)
    try:
        with open(label_path, 'r') as f:
            labels = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File not found at {label_path}")
        exit()

    rotated_image, rotated_label = rotate_image_and_label(image, labels, 50)

    draw_polygon_on_image(rotated_image, rotated_label)
    bb = plot_bounding_boxes(rotated_image, rotated_label)
    cv2.imshow("Centro di gravita", bb)
    cv2.waitKey(0)