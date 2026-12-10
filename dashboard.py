import streamlit as st
import pandas as pd

from datetime import datetime
from database import create_tables, connect_db
from register import register_student


st.set_page_config(
    page_title='SmartAttend AI',
    page_icon='🎓',
    layout='wide'
)

create_tables()

st.title('SmartAttend AI')
st.caption('AI-Powered Face Recognition Attendance System')

menu = st.sidebar.radio(
    'Navigation',
    [
        'Dashboard',
        'Register Student',
        'Registered Students',
        'Attendance Reports',
        'Start Attendance'
    ]
)


# DASHBOARD

if menu == 'Dashboard':

    st.header('Attendance Overview')

    selected_date = st.date_input(
        'Select Date',
        datetime.now().date()
    )

    conn = connect_db()

    students = pd.read_sql_query(
        'SELECT * FROM students',
        conn
    )

    attendance = pd.read_sql_query("""
        SELECT students.name,
               attendance.date,
               attendance.time
        FROM attendance
        JOIN students
        ON attendance.student_id = students.student_id
        WHERE attendance.date = ?
        ORDER BY attendance.time
    """, conn, params=(str(selected_date),))

    conn.close()

    total = len(students)
    present = len(attendance)
    absent = total - present

    if total > 0:
        percentage = round((present / total) * 100, 2)
    else:
        percentage = 0

    col1, col2, col3, col4 = st.columns(4)

    col1.metric('Total Students', total)
    col2.metric('Present', present)
    col3.metric('Absent', absent)
    col4.metric('Attendance Rate', f'{percentage}%')

    st.subheader('Attendance Records')

    st.dataframe(
        attendance,
        use_container_width=True,
        hide_index=True
    )

    if total > 0:

        chart_data = pd.DataFrame({
            'Status': ['Present', 'Absent'],
            'Students': [present, absent]
        })

        st.bar_chart(
            chart_data,
            x='Status',
            y='Students'
        )


# STUDENT REGISTRATION

elif menu == 'Register Student':

    st.header('Register New Student')

    name = st.text_input('Student Name')
    email = st.text_input('Email Address')

    image = st.file_uploader(
        'Upload Face Image',
        type=['jpg', 'jpeg', 'png']
    )

    if image is not None:
        st.image(image, width=250)

    consent = st.checkbox(
        'The student has consented to face recognition '
        'and attendance data storage.'
    )

    if st.button('Register Student'):

        if not consent:
            st.warning('Student consent is required')

        else:

            result = register_student(
                name, email, image
            )

            if result == 'Student registered successfully':
                st.success(result)

            else:
                st.error(result)


# REGISTERED STUDENTS

elif menu == 'Registered Students':

    st.header('Registered Students')

    conn = connect_db()

    students = pd.read_sql_query("""
        SELECT student_id, name, email
        FROM students
        ORDER BY student_id
    """, conn)

    conn.close()

    st.metric('Total Students', len(students))

    st.dataframe(
        students,
        use_container_width=True,
        hide_index=True
    )


# ATTENDANCE REPORTS

elif menu == 'Attendance Reports':

    st.header('Attendance Reports')

    col1, col2 = st.columns(2)

    start_date = col1.date_input(
        'Start Date',
        datetime.now().date()
    )

    end_date = col2.date_input(
        'End Date',
        datetime.now().date()
    )

    if start_date > end_date:

        st.error('Start date cannot be after end date')

    else:

        conn = connect_db()

        records = pd.read_sql_query("""
            SELECT students.student_id,
                   students.name,
                   attendance.date,
                   attendance.time
            FROM attendance
            JOIN students
            ON attendance.student_id = students.student_id
            WHERE attendance.date BETWEEN ? AND ?
            ORDER BY attendance.date, attendance.time
        """, conn, params=(
            str(start_date),
            str(end_date)
        ))

        conn.close()

        st.metric('Total Records', len(records))

        st.dataframe(
            records,
            use_container_width=True,
            hide_index=True
        )

        csv = records.to_csv(index=False)

        st.download_button(
            label='Download CSV Report',
            data=csv,
            file_name='attendance_report.csv',
            mime='text/csv'
        )


# START ATTENDANCE

elif menu == 'Start Attendance':

    st.header('Start Face Recognition')

    st.info(
        'Open another terminal, activate the virtual '
        'environment and run the following command.'
    )

    st.code('python main.py', language='bash')

    st.write('Press Q to stop face recognition.')

    st.write(
        'After recording attendance, return to the '
        'dashboard and refresh the page.'
    )