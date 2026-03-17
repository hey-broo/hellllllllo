import cv2
from face_module import recognize_face
from uniform_module import detect_uniform
from database import get_student

def process_frame(frame):

    name = recognize_face(frame)
    student = get_student(name)

    id_card, blazer = detect_uniform(frame)

    if name != "Unknown" and id_card and blazer:
        status = "UNIFORM OK"
        color = (0, 255, 0)
    else:
        status = "NOT IN UNIFORM"
        color = (0, 0, 255)

    display_name = name if student else "Unknown"

    cv2.putText(frame, f"Name: {display_name}", (10,30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

    cv2.putText(frame, f"ID Card: {id_card}", (10,60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)

    cv2.putText(frame, f"Blazer: {blazer}", (10,90),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)

    cv2.putText(frame, f"Status: {status}", (10,130),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    return frame