import cv2
import numpy as np
import face_recognition as fr

from database import connect_db


def load_students():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT student_id, name, image_path
        FROM students
    """)

    students = cursor.fetchall()

    conn.close()

    return students


def facencode(students):

    encode_list = []
    student_ids = []
    names = []

    for student in students:

        student_id, name, image_path = student

        img = cv2.imread(image_path)

        if img is None:
            continue

        cvt_img = cv2.cvtColor(
            img, cv2.COLOR_BGR2RGB
        )

        face_loc = fr.face_locations(cvt_img)

        face_enc = fr.face_encodings(
            cvt_img, face_loc
        )

        if len(face_enc) == 1:

            encode_list.append(face_enc[0])
            student_ids.append(student_id)
            names.append(name)

    return encode_list, student_ids, names


def recognize_face(encoded_face_known, encoding):

    if len(encoded_face_known) == 0:
        return None

    matches = fr.compare_faces(
        encoded_face_known, encoding,
        tolerance=0.5
    )

    distance = fr.face_distance(
        encoded_face_known, encoding
    )

    index = np.argmin(distance)

    if matches[index]:
        return index

    return None