import cv2

img=cv2.imread("test_img.png",0)
# img_2=cv2.imwrite("test_img.jpg",img)

img_1=cv2.absdiff(img,cv2.imread("test_img.jpg",0))

added=cv2.add(img,img_1)

cv2.imshow("r",img)
cv2.imshow("a",img)
cv2.imshow("1",img_1)
cv2.waitKey(0)