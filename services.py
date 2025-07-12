from glob import glob
import os
import cv2
from library.noise import *
from noise_data import NoiseData
import random

class Services:
    image_list = []
    output_path = ""
    perc_tot = 1.0

    def __init__(self, image_list, output_path, perc_tot):
        self.image_list = image_list
        self.output_path = output_path
        self.perc_tot = perc_tot


    def __read_file(self, input_path) -> cv2.typing.MatLike:
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"Path '{input_path}' non esistente.")

        # image_extensions = ("*.jpg", "*.jpeg", "*.png", "*.bmp")
        image_files = []

        # for ext in image_extensions:
        image_files.extend(glob(input_path)) # os.path.join(input_path, ext)

        if not image_files:
            raise FileNotFoundError("Nessuna immagine trovata nella cartella.")
        image_path = image_files[0]
        image = cv2.imread(image_path)

        if image is None:
            raise ValueError(f"Immagine non valida o non leggibile: {image_path}")
        return image

    def __save_image(self, image, filename):
        if not os.path.exists(self.output_path):
            os.makedirs(self.output_path)
        out_path = os.path.join(self.output_path, filename)
        success = cv2.imwrite(out_path, image)
        if not success:
            raise IOError(f"Errore durante il salvataggio dell'immagine in: {out_path}")
        return out_path
    
    def apply_distortion(self, noise_data_list : list):
        if len(self.image_list) == 0 :
            return
        if len(noise_data_list) == 0 and not (isinstance(noise_data_list, NoiseData)):
            return

        n = int(len(self.image_list) * self.perc_tot)
        selected_images = np.random.choice(self.image_list, size=n, replace=False)

        for image_path in selected_images:
            image = self.__read_file(image_path)
            # Lightness

            # Blur

            # Noise
            for noise in noise_data_list:
                if noise.typology == "gaussian":
                    std_rand = random.uniform(0, noise.values[0])
                    while std_rand < 0e-16:
                        std_rand = random.uniform(0, noise.values[0])
                    image = add_gaussian_noise(image, std_dev=std_rand)

            self.__save_image(image, os.path.basename(image_path))

            # Geometric



