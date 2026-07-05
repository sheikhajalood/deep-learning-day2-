from ultralytics import YOLO
model=YOLO("yolov8n.pt")

model.train(data="D:\\INTERNSHIP FULL CODES\\RISS TECH\\DAY2(deep learning)\\pothole-detection-1\\data.yaml",epochs=5,imgsz=640)