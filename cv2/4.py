import numpy as np
import cv2
import matplotlib.pyplot as plt

def zhifang(image):
    h, w = image.shape

    hist = np.bincount(image.flatten(), minlength=256)
    cdf = np.cumsum(hist) / (h * w)
    cdf_min = cdf[np.nonzero(cdf)][0]
    table = np.round((cdf - cdf_min) / (1 - cdf_min) * 255)
    table = np.clip(table, 0, 255).astype(np.uint8)

    return table[image]

image = cv2.imread('ayaka.png', cv2.IMREAD_GRAYSCALE)
image = cv2.resize(image, (0, 0), fx=0.25, fy=0.25)
result = zhifang(image)
output = np.hstack((image, result))
cv2.imwrite('4.png', output)
