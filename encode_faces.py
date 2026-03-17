import face_recognition
import os
import pickle

dataset_path = "dataset/student_images"

encodings = []
names = []

for person in os.listdir(dataset_path):
    person_folder = os.path.join(dataset_path, person)

    for img_name in os.listdir(person_folder):
        img_path = os.path.join(person_folder, img_name)

        image = face_recognition.load_image_file(img_path)
        face_encs = face_recognition.face_encodings(image)

        if len(face_encs) > 0:
            encodings.append(face_encs[0])
            names.append(person)

data = {"encodings": encodings, "names": names}

with open("models/face_model.pkl", "wb") as f:
    pickle.dump(data, f)

print("✅ Face model created")