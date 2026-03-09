import cv2
import numpy as np

def detect_skin_tone(image_path):

    img = cv2.imread(image_path)

    avg_color = np.mean(img, axis=(0,1))

    brightness = np.mean(avg_color)

    if brightness > 200:
        return "Fair"

    elif brightness > 150:
        return "Medium"

    elif brightness > 100:
        return "Olive"

    else:
        return "Deep"