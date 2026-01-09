import cv2
from PIL import Image

img = cv2.imread("img.png") #reads the png image
cv2.imwrite("img.jpg",img) #convert the png image to jpg

jpg=cv2.imread("img.jpg") #reading jpg image

piljpg=Image.open("img.jpg") 
print(piljpg.format) #to show JPEG format

cv2.imshow("difference",(cv2.absdiff(jpg,img))*20) #Amplified difference to show loss clearly
cv2.imshow("PNG Image",img)
cv2.imshow("JPG Image",jpg)

cv2.waitKey(0)
cv2.destroyAllWindows()

"""It works by taking the original image and the obtained JPEG image and computing their 
absolute difference using the formula
absdiff = |original image − JPEG image|"""

# The absolute difference operation reveals JPEG’s lossy nature by highlighting non-zero 
# pixel changes between the original and compressed images.