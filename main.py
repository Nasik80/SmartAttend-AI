import cv2
import face_recognition as fr

from datetime import datetime

from database import create_tables
from recognition import (
    load_students,
    facencode,
    recognize_face
)
from attendance import mark_attendance


create_tables()

students = load_students()

encoded_face_known, student_ids, names = facencode(
    students
)

if len(encoded_face_known) == 0:
    print('No registered faces found')
    exit()

print('Registered students:', names)
print('Face encoding completed')

attendance_marked = set()

video = cv2.VideoCapture(0)

while True:

    success, img = video.read()

    if not success:
        print('Failed to open camera')
        break

    cvt_img = cv2.cvtColor(
        img, cv2.COLOR_BGR2RGB
    )

    face_loc = fr.face_locations(cvt_img)

    face_enc = fr.face_encodings(
        cvt_img, face_loc
    )

    for encoding, face in zip(face_enc, face_loc):

        index = recognize_face(
            encoded_face_known, encoding
        )

        if index is not None:

            name = names[index]
            student_id = student_ids[index]

            today = datetime.now().strftime('%Y-%m-%d')

            record = (student_id, today)

            if record not in attendance_marked:

                mark_attendance(student_id, name)

                attendance_marked.add(record)

            color = (0, 255, 0)

        else:

            name = 'UNKNOWN'
            color = (0, 0, 255)

        y1, x2, y2, x1 = face

        cv2.rectangle(
            img,
            (x1, y1),
            (x2, y2),
            color,
            2
        )

        cv2.putText(
            img,
            name,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_COMPLEX,
            0.8,
            color,
            2
        )

    cv2.imshow('SmartAttend AI', img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()