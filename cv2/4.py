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

image = cv2.imread('robin.png', cv2.IMREAD_GRAYSCALE)
image = cv2.resize(image, (0, 0), fx=0.25, fy=0.25)
result = zhifang(image)

plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.imshow(image, cmap='gray')
plt.title('Original Image')
plt.axis('off')

plt.subplot(2, 2, 2)
plt.imshow(result, cmap='gray')
plt.title('Equalized Image')
plt.axis('off')

plt.subplot(2, 2, 3)
plt.hist(image.flatten(), bins=256, range=(0, 256))
plt.title('Original Histogram')

plt.subplot(2, 2, 4)
plt.hist(result.flatten(), bins=256, range=(0, 256))
plt.title('Equalized Histogram')

plt.tight_layout()
plt.savefig('histogram.png', dpi=300, bbox_inches='tight')
plt.show()

cv2.imwrite('equalized.png', result)
