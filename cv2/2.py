import numpy as np
import cv2

def grad(image):
    gx = cv2.Sobel(image, cv2.CV_64F, 1, 0, ksize=3)
    gy = cv2.Sobel(image, cv2.CV_64F, 0, 1, ksize=3)
    li = np.sqrt(gx**2 + gy**2)
    angle = np.arctan2(gy, gx) * 180 / np.pi
    angle = (angle + 180) % 180
    return li, angle

def nms(li, angle):
    h, w = li.shape
    result = np.zeros((h, w), dtype=np.float64)
    for i in range(1, h-1):
        for j in range(1, w-1):
            a = angle[i, j]
            m = li[i, j]
            if a < 22.5 or a >= 157.5:
                p1, p2 = li[i, j-1], li[i, j+1]
            elif a < 67.5:
                p1, p2 = li[i-1, j-1], li[i+1, j+1]
            elif a < 112.5:
                p1, p2 = li[i-1, j], li[i+1, j]
            else:
                p1, p2 = li[i-1, j+1], li[i+1, j-1]
            if m >= p1 and m >= p2:
                result[i, j] = m
    return result

def edge_connection(image, low, high):
    result = np.zeros(image.shape, dtype=np.uint8)
    result[image >= high] = 255
    result[(image >= low) & (image < high)] = 128
    h, w = image.shape
    stack = list(zip(*np.where(image == 255)))
    while stack:
        i, j = stack.pop()
        for di in [-1, 0, 1]:
            for dj in [-1, 0, 1]:
                x = i + di
                y = j + dj
                if 0 <= x < h and 0 <= y < w:
                    if image[x, y] == 128:
                        image[x, y] = 255
                        stack.append((x, y))
    image[image == 128] = 0
    return image


image = cv2.imread('robin.png', cv2.IMREAD_GRAYSCALE)
image = cv2.resize(image, (0, 0), fx=0.25, fy=0.25)

blur = cv2.GaussianBlur(image, (5, 5), 1.4)
li, angle = grad(blur)
nms = nms(li, angle)
result = edge_connection(nms, 50, 150)

li_show = (li / max(li.max(), 1) * 255).astype(np.uint8)
nms_show = (nms / max(nms.max(), 1) * 255).astype(np.uint8)

output = np.hstack((li_show, nms_show, result))
cv2.imwrite('2.png', output)
