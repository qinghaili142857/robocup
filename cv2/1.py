import numpy as np
import cv2

def sobel(image):
    sobelx = np.array([[1, 0, -1],
                       [2, 0, -2],
                       [1, 0, -1]])
    
    sobely = np.array([[1, 2, 1],
                       [0, 0, 0],
                       [-1, -2, -1]])

    h, w = image.shape[:2]
    padded = np.pad(image, 1, mode='reflect')
    x = np.zeros((h, w))
    y = np.zeros((h, w))
    for i in range(h):
        for j in range(w):
            region = padded[i:i+3, j:j+3]
            x[i, j] = np.sum(region * sobelx)
            y[i, j] = np.sum(region * sobely)
    result = np.sqrt(x**2 + y**2)
    result = (result / np.max(result) * 255).astype(np.uint8)
    return result

image = cv2.imread('ayaka.png', cv2.IMREAD_GRAYSCALE)
image = cv2.resize(image, (0, 0), fx=0.25, fy=0.25)
image = image.astype(np.float64)

result = sobel(image)
cv2.imwrite('1.png', result)
