import cv2
import library.noise as noise
import library.focus as focus
import library.ligthness as ligth
import matplotlib.pyplot as plt
import numpy as np

from noise_data import NoiseData
from services import Services
# from ui import input_path
from glob import glob
import os

input_path = 'dataset/BrainTumor/BrainTumorYolov11/train/images/'
ext = '*.jpg'
image_list = []
image_list.extend(glob(os.path.join(input_path, ext)))


noise_data = [NoiseData("gaussian", [35]),
              NoiseData("focus_blur", [0.10]), NoiseData("geometric", [45])]

s = Services(image_list, 'dataset/Distorted/', 0.5)
s.apply_distortion(noise_data)


"""image = cv2.imread('dataset/BrainTumor/BrainTumorYolov11/test/images/30_jpg.rf.ed67030833ab55428267e6f9c38cc730.jpg')

contrast = ligth.contrast_correction(image, 90, 100)

cv2.imshow('Image', image)
cv2.imshow('Contrast', contrast)

def plot_histogram(img, title="Histogram"):
    color = ('b', 'g', 'r')
    plt.figure()
    plt.title(title)
    for i, col in enumerate(color):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])
        plt.plot(hist, color=col)
        plt.xlim([0, 256])
    plt.xlabel('Pixel Value')
    plt.ylabel('Frequency')

plot_histogram(image, title="Original Image Histogram")
plot_histogram(contrast, title="Contrast Adjusted Image Histogram")

plt.show()
cv2.waitKey(0)"""
