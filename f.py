from ultralytics import YOLO
model=YOLO("yolov8n.pt")
model.train(data="D:\\INTERNSHIP FULL CODES\\RISS TECH\\DAY2(deep learning)\\cat-dog-dog-cat-1\\data.yaml",epochs=100,imgsz=640)
