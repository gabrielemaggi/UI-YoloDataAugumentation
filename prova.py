import cv2
import numpy as np

import cv2
import numpy as np


def add_gaussian_noise(image, mean=0, std=5):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    noise = np.random.normal(mean, std, gray.shape).astype(np.float32)
    noisy_gray = gray.astype(np.float32) + noise
    noisy_gray = np.clip(noisy_gray, 0, 255).astype(np.uint8)
    return noisy_gray


image = cv2.imread('dataset/BrainTumor/BrainTumorYolov11/train/images/4_jpg.rf.02d22bbaeb3dcac64ef99e82dfd946e9.jpg')

print(type(image))

noisy_image = add_gaussian_noise(image)

cv2.imshow('standard', image)
cv2.imshow('noisy', noisy_image)

cv2.waitKey(0)
cv2.destroyAllWindows()