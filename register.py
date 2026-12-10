import os
import cv2
import numpy as np
import face_recognition as fr

from uuid import uuid4
from database import connect_db


def register_student(name, email, image):

    name = name.strip()
    email = email.strip().lower()

    if not name or not email:
        return 'Please enter all details'

    if image is None:
        return 'Please upload an image'

    image_array = np.frombuffer(
        image.getvalue(), dtype=np.uint8
    )

    img = cv2.imdecode(
        image_array, cv2.IMREAD_COLOR
    )

    if img is None:
        return 'Invalid image'

    cvt_img = cv2.cvtColor(
        img, cv2.COLOR_BGR2RGB
    )

    face_loc = fr.face_locations(cvt_img)

    if len(face_loc) != 1:
        return 'Image must contain exactly one face'

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        'SELECT email FROM students WHERE email = ?',
        (email,)
    )

    if cursor.fetchone() is not None:
        conn.close()
        return 'Student already registered'

    os.makedirs('images', exist_ok=True)

    image_path = f'images/{uuid4().hex}.jpg'

    if not cv2.imwrite(image_path, img):
        conn.close()
        return 'Unable to save image'

    cursor.execute("""
        INSERT INTO students(name, email, image_path)
        VALUES (?, ?, ?)
    """, (name, email, image_path))

    conn.commit()
    conn.close()

    return 'Student registered successfully'