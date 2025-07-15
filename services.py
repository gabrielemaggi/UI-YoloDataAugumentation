import shutil
from glob import glob
import os

from library.noise import *
from library.focus import *
from library.ligthness import *
from library.geometric import *

from noise_data import NoiseData
import random
import re



class Services:
    image_list = []
    output_path = ""
    input_path = ""
    perc_tot = 1.0

    def __init__(self, image_list, output_path, perc_tot):
        self.image_list = image_list
        self.output_path = output_path
        self.perc_tot = perc_tot

        self.__init_input_path()
        self.__copy_yolo_dir()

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

    def __read_label(self, label_path):
        try:
            with open(label_path, 'r') as f:
                labels = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"Error: File not found at {label_path}")
            exit()
        return labels

    def __save_image(self, image, label, filename_image, filename_label):
        if not os.path.exists(self.output_path):
            os.makedirs(self.output_path)

        IMAGE_DIR = self.output_path + "images/"
        LABEL_DIR = self.output_path + "labels/"

        if not os.path.exists(IMAGE_DIR):
            os.makedirs(IMAGE_DIR)
        if not os.path.exists(LABEL_DIR):
            os.makedirs(LABEL_DIR)

        out_img_path = os.path.join(IMAGE_DIR, filename_image)
        success = cv2.imwrite(out_img_path, image)
        if not success:
            raise IOError(f"Errore durante il salvataggio dell'immagine in: {out_img_path}")

        out_label_path = os.path.join(LABEL_DIR, filename_label)
        with open(out_label_path, "w") as file:
            if (isinstance(label, str)):
                file.write(label)
            elif (isinstance(label, list)):
                for l in label:
                    file.write(l + "\n")
        # return out_img_path, out_label_path

    def __parse_path(self, image_path):
        # Replace 'images/' with 'labels/' and '.jpg' (or other extensions) with '.txt'
        label_path = re.sub(r'/images/(.*)\.(jpg|jpeg|png)$', r'/labels/\1.txt', image_path)
        return label_path

    def __distorsions(self, noise_data_list, image, label):
        for noise in noise_data_list:
            if noise.typology == "lightness":
                meanpoint = (noise.values[0] + noise.values[1]) // 2
                min_v = random.randint(noise.values[0], meanpoint)
                max_v = random.randint(meanpoint+1, noise.values[1])
                image = contrast_correction(image, out_min=min_v, out_max=max_v)

            # Blur
            if noise.typology == "focus_blur":
                sigma = random.uniform(0, noise.values[0])
                while sigma < 0e-12:
                    sigma = random.uniform(0, noise.values[0])
                image = apply_focus_blur(image, sigma=sigma)

            if noise.typology == "motion_blur":
                ksize = random.randint(0, noise.values[0])
                angle = random.uniform(-360, 360)
                while ksize < 0e-12:
                    ksize = random.randint(0, noise.values[0])
                image = apply_motion_blur(image, ksize=ksize, angle=angle)

            # Noise
            if noise.typology == "gaussian":
                std_rand = random.uniform(0, noise.values[0])
                while std_rand < 0e-12:
                    std_rand = random.uniform(0, noise.values[0])
                image = add_gaussian_noise(image, std_dev=std_rand)

            if noise.typology == "salt_pepper":
                amount = random.uniform(0.0, noise.values[0])
                while amount < 0e-12:
                    amount = random.uniform(0, noise.values[0])
                image = add_salt_and_pepper_noise(image, amount=amount)

            # Geometry
            if noise.typology == "geometric":
                angle = random.uniform(-noise.values[0], noise.values[0])
                image, label = rotate_image_and_label(image, label, angle=angle)

        return image, label

    def preview(self, noise_data_list):

        image_path = np.random.choice(self.image_list, size=1)[0]
        # print(image_path)
        image = self.__read_file(image_path)
        label = self.__read_label(self.__parse_path(image_path))
        nimage, nlabel = self.__distorsions(noise_data_list, image, label)
        return image, nimage, label, nlabel

    def apply_distortion(self, noise_data_list : list):
        if len(self.image_list) == 0 :
            return
        if len(noise_data_list) == 0 and not (isinstance(noise_data_list, NoiseData)):
            return

        n = int(len(self.image_list) * self.perc_tot)
        # TODO: Parallelizzare
        selected_images = np.random.choice(self.image_list, size=n, replace=False)

        for image_path in selected_images:
            image = self.__read_file(image_path)
            label = self.__read_label(self.__parse_path(image_path))

            image, label = self.__distorsions(noise_data_list, image, label)

            self.__save_image(image, label, os.path.basename(image_path), os.path.basename(self.__parse_path(image_path)))

        selected_set = set(selected_images)
        oimages = [img for img in self.image_list if img not in selected_set]

        for image_path in oimages:
            image = self.__read_file(image_path)
            label = self.__read_label(self.__parse_path(image_path))
            self.__save_image(
                image,
                label,
                os.path.basename(image_path),
                os.path.basename(self.__parse_path(image_path))
            )


    def __copy_yolo_dir(self):
        if not os.path.exists(self.output_path):
            os.makedirs(self.output_path)

        distorted_dir = os.path.join(self.output_path, 'train/')

        for dir_name in ['train']:
            dir_path = os.path.join(self.output_path, dir_name)
            if not os.path.exists(dir_path):
                os.makedirs(dir_path)

        data_yml_path = os.path.join(self.input_path, 'data.yaml')
        if os.path.exists(data_yml_path):
            shutil.copy(data_yml_path, self.output_path)
        else:
            print(f"Warning: 'data.yml' not found in '{self.input_path}'.")

        for dir_name in ['test', 'valid']:
            src_dir = os.path.join(self.input_path, dir_name)
            dst_dir = os.path.join(self.output_path, dir_name)
            if os.path.exists(src_dir):
                shutil.copytree(src_dir, dst_dir)
            else:
                print(f"Warning: '{dir_name}' directory not found in '{self.input_path}'.")

        self.output_path = distorted_dir


    def __init_input_path(self):
        url = self.image_list[0]
        parts = url.split('/')
        self.input_path = '/'.join(parts[:len(parts) - 3]) + '/'


