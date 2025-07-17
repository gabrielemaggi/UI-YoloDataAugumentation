from disturbs.geometric import *

IMAGE = 'dataset/BrainTumor/BrainTumorYolov11/test/images/10_jpg.rf.efaf1af26de11dabdda3214f4457c931.jpg'
LABEL = 'dataset/BrainTumor/BrainTumorYolov11/test/labels/10_jpg.rf.efaf1af26de11dabdda3214f4457c931.txt'

image, label = rotate_image_and_label_multi(IMAGE, LABEL, 45)
