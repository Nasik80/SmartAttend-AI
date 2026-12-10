from datetime import datetime
from database import connect_db


def mark_attendance(student_id, name):

    now = datetime.now()

    date = now.strftime('%Y-%m-%d')
    time = now.strftime('%H:%M:%S')

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO attendance(
            student_id, date, time
        )
        VALUES (?, ?, ?)
    """, (student_id, date, time))

    if cursor.rowcount > 0:
        print(name, date, time, 'Attendance marked')

    conn.commit()
    conn.close()