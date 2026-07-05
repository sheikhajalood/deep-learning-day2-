from ultralytics import YOLO
model=YOLO("D:\\INTERNSHIP FULL CODES\\RISS TECH\\DAY2(deep learning)\\runs\\detect\\train-4\\weights\\best.pt")
import cv2
c=cv2.VideoCapture("D:\\INTERNSHIP FULL CODES\\RISS TECH\\DAY2(deep learning)\\mixkit-potholes-in-a-rural-road-25208-hd-ready.mp4")
while True:
    r,f=c.read()

    d=model(f)
    k=d[0].plot()

    cv2.imshow("pothole",k)
    cv2.imwrite("abd.jpg",f)
    cv2.waitKey(1)