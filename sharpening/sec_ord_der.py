import cv2
import numpy as np

img = cv2.imread("test_img.png", 0)

h, w = img.shape
lap = np.zeros_like(img, dtype=np.int16)

for x in range(1, h-1):
    for y in range(1, w-1):
        lap[x, y] = (
            img[x+1, y] - 4*img[x, y] + img[x-1, y]
            + img[x, y+1] + img[x, y-1]
        )

lap = np.clip(lap, 0, 255).astype(np.uint8)

sharpened = cv2.add(img, lap)

rgb_img = cv2.cvtColor(sharpened, cv2.COLOR_GRAY2BGR)

cv2.imshow("Laplacian", lap)

cv2.imshow("O", rgb_img)


kernel=np.array([[0,-1,0],
                 [-1,5,-1],
                 [0,-1,0]])


print("\n----Laplacian(Composite) filter applied----")
cv2.imshow("ib",cv2.filter2D(cv2.imread("test_img.png",0),-1,kernel))


cv2.imshow("Sharpened image", sharpened)
cv2.waitKey(0)