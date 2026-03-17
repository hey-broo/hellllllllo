import face_recognition
import pickle
import cv2

with open("models/face_model.pkl", "rb") as f:
    data = pickle.load(f)

encodings = data["encodings"]
names = data["names"]

def recognize_face(frame):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    boxes = face_recognition.face_locations(rgb)
    faces = face_recognition.face_encodings(rgb, boxes)

    name = "Unknown"

    for face in faces:
        matches = face_recognition.compare_faces(encodings, face)
        if True in matches:
            idx = matches.index(True)
            name = names[idx]

    return name