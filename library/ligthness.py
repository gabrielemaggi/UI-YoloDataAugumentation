import cv2
import numpy as np

def contrast_correction(img, out_min=100, out_max=150):
        """
        Comprime i valori dell'immagine in un intervallo definito
        Args:
            img (np.ndarray): Input image (grayscale or BGR).
            out_min (int): Minimum intensity of output.
            out_max (int): Maximum intensity of output.
        """
        if len(img.shape) == 2:
            img = img.astype(np.float32)
            img_norm = (img - np.min(img)) / (np.max(img) - np.min(img))  # normalize to 0–1
            low_contrast = img_norm * (out_max - out_min) + out_min
            return np.clip(low_contrast, 0, 255).astype(np.uint8)

        elif len(img.shape) == 3:
            result = np.zeros_like(img, dtype=np.uint8)
            for i in range(3):
                ch = img[:, :, i].astype(np.float32)
                ch_norm = (ch - np.min(ch)) / (np.max(ch) - np.min(ch))
                low_contrast = ch_norm * (out_max - out_min) + out_min
                result[:, :, i] = np.clip(low_contrast, 0, 255).astype(np.uint8)
            return result

        else:
            raise ValueError("Unsupported image format")