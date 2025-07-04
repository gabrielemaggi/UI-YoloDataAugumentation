import cv2
import numpy as np
import random 

def add_gaussian_noise(image, mean=0, std_dev=25):
    image = image.astype(np.float32) / 255.0  
    gaussian_noise = np.random.normal(mean, std_dev / 255.0, image.shape)
    noisy_image = image + gaussian_noise
    noisy_image = np.clip(noisy_image, 0, 1)
    noisy_image = (noisy_image * 255).astype(np.uint8)
    return noisy_image

def add_gaussian_noise(image, mean=0, std_dev=25):
    if image.ndim == 3:
        if image.shape[2] == 3:
            print("Image is a color image (RGB/BGR). Applying noise to all channels.")
        else:
            print(f"Image has {image.shape[2]} channels. Treating as multi-channel image.")
    elif image.ndim == 2:
        print("Image is a grayscale image. Applying noise.")

    image = image.astype(np.float32) / 255.0 
    gaussian_noise = np.random.normal(mean, std_dev / 255.0, image.shape)
    noisy_image = image + gaussian_noise
    noisy_image = np.clip(noisy_image, 0, 1)
    noisy_image = (noisy_image * 255).astype(np.uint8)

    return noisy_image

def add_salt_and_pepper_noise(image, salt_vs_pepper=0.5, amount=0.04):
    noisy_image = np.copy(image)
    num_salt = np.ceil(amount * image.size * salt_vs_pepper).astype(int)
    num_pepper = np.ceil(amount * image.size * (1.0 - salt_vs_pepper)).astype(int)
    for _ in range(num_salt):
        i = random.randint(0, image.shape[0] - 1)
        j = random.randint(0, image.shape[1] - 1)
        if image.ndim == 3:  
            noisy_image[i, j, :] = 255
        else:  
            noisy_image[i, j] = 255
    for _ in range(num_pepper):
        i = random.randint(0, image.shape[0] - 1)
        j = random.randint(0, image.shape[1] - 1)
        if image.ndim == 3:  
            noisy_image[i, j, :] = 0
        else:  
            noisy_image[i, j] = 0

    return noisy_image

# PATH = '../dataset/BrainTumor/BrainTumorYolov11/train/images/1900_jpg.rf.4614348abb6afdf6a82c3165bb25f7eb.jpg'
PATH = "/home/gabriele/Pictures/brain.jpg"
original_image = cv2.imread(PATH)
# original_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)

if original_image is None:
    raise Exception("Image not loaded properly. Check the file path.")
 
noisy_sp_image = add_salt_and_pepper_noise(original_image, 0.5, 0.04)
noisy_gs_image = add_gaussian_noise(original_image, 0, 100)
 
cv2.imshow("Original Image", original_image)
cv2.imshow("Noisy Image salt and pepper", noisy_sp_image)
cv2.imshow("Noisy Image gauss", noisy_gs_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
