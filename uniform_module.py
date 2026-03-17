from ultralytics import YOLO

model = YOLO("models/best.pt")

def detect_uniform(frame):
    results = model(frame)[0]

    id_card = False
    blazer = False

    for box in results.boxes:
        cls = int(box.cls[0])

        if cls == 0:
            id_card = True
        elif cls == 1:
            blazer = True

    return id_card, blazer