import numpy as np
import cv2

def grad(image):
    gx = cv2.Sobel(image, cv2.CV_64F, 1, 0, ksize=3)
    gy = cv2.Sobel(image, cv2.CV_64F, 0, 1, ksize=3)
    return gx, gy

def harris(gx, gy, size, alpha=0.04):
    a = cv2.GaussianBlur(gx**2, (size, size), 1.0)
    b = cv2.GaussianBlur(gy**2, (size, size), 1.0)
    c = cv2.GaussianBlur(gx*gy, (size, size), 1.0)
    R = a*b - c**2 - alpha*(a+b)**2
    return R

def nms(R, threshold):
    h, w = R.shape
    result = np.zeros((h, w), dtype=np.uint8)
    for i in range(1, h-1):
        for j in range(1, w-1):
            if R[i, j] > threshold:
                if R[i, j] == np.max(R[i-1:i+2, j-1:j+2]):
                    result[i, j] = 255
    return result

image = cv2.imread('ayaka.png', cv2.IMREAD_COLOR)
image = cv2.resize(image, (0, 0), fx=0.25, fy=0.25)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 1.0)
gx, gy = grad(blur)

R = harris(gx, gy, 5)
corners = nms(R, 0.01 * R.max())
result = image.copy()
y, x = np.where(corners == 255)
for i, j in zip(y, x):
    cv2.circle(result, (j, i), 2, (0, 0, 255), -1)
cv2.imwrite('3.png', result)
