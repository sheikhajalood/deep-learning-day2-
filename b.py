from ultralytics import YOLO
model=YOLO("D:\\INTERNSHIP FULL CODES\\RISS TECH\\DAY2(deep learning)\\runs\\detect\\train-2\\weights\\best.pt")
import cv2
c=cv2.VideoCapture(0)
while True:
    r,f=c.read()

    d=model(f)
    k=d[0].plot()

    cv2.imshow("fff",k)
    cv2.imwrite("abb.jpg",f)
    cv2.waitKey(1)
    