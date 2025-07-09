import cv2
import library.noise as noise
import library.focus as focus
import library.ligthness as ligth
import matplotlib.pyplot as plt
import numpy as np

image = cv2.imread('dataset/BrainTumor/BrainTumorYolov11/test/images/30_jpg.rf.ed67030833ab55428267e6f9c38cc730.jpg')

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
cv2.waitKey(0)
