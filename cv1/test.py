import cv2

img = cv2.imread('/home/lihaoxuan/robocup/hw1-python/python/1eefd87cf6d4500b8ed2c03c81bbac20_720.png')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray, 100, 200)

cv2.imshow('Edges', edges)

cv2.waitKey(0)
cv2.destroyAllWindows()
