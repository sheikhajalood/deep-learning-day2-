import cv2 
a=cv2.imread("img.jpg")
cv2.imshow("cat",a)
cv2.waitKey(0)
b=cv2.resize(a,(900,700))
cv2.imshow("dog",b)
cv2.waitKey(0)