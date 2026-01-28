from ultralytics import YOLO
model = YOLO("yolov8n.yaml")
result = model.train(data="coco128.yaml", epochs=300)
