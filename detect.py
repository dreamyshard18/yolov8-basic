from ultralytics import YOLO

model = YOLO("yolov8n.pt")
results=model.predict(source="indian_street_photography.jpg", save=True)
