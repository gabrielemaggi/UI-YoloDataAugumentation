import cv2
import library.noise as noise
import library.focus as focus
image = cv2.imread('dataset/BrainTumor/BrainTumorYolov11/test/images/30_jpg.rf.ed67030833ab55428267e6f9c38cc730.jpg')

# print(type(image))
#noisy_image = noise.add_salt_and_pepper_noise(image, 1)
#gn_image = noise.add_gaussian_noise(noisy_image)


motion_focus = focus.apply_focus_blur(image, (31, 31), 5)

cv2.imshow('standard', image)
cv2.imshow('noisy', motion_focus)

cv2.waitKey(0)
#cv2.destroyAllWindows()