import streamlit as st
from db_connection import get_connection

def marks_page():
    conn=get_connection()
    cursor=conn.cursor()
    st.title("Student Marks Management")

    cursor = conn.cursor()

    try:
        cursor.execute("SELECT std_id, name FROM students")
        students = cursor.fetchall()

        if not students:
            st.warning("No students found.")
            return

        student_options = {
            f"{s[0]} - {s[1]}": s[0] for s in students
        }

        selected = st.selectbox(
            "Select Student",
            list(student_options.keys())
        )

        std_id = student_options[selected]

        subject = st.text_input("Subject")
        exam_name = st.text_input("Exam Name")

        marks_obtained = st.number_input(
            "Marks Obtained", min_value=0.0
        )

        max_marks = st.number_input(
            "Maximum Marks", min_value=1.0, value=100.0
        )

        exam_date = st.date_input("Exam Date")

        if st.button("Save Marks"):
            if not subject.strip() or not exam_name.strip():
                st.error("Enter subject and exam name.")

            elif marks_obtained > max_marks:
                st.error("Marks cannot exceed maximum marks.")

            else:
                sql = """
                INSERT INTO marks
                (std_id, subject, exam_name,
                 marks_obtained, max_marks, exam_date)
                VALUES (%s, %s, %s, %s, %s, %s)
                """

                values = (
                    std_id, subject, exam_name,
                    marks_obtained, max_marks, exam_date
                )

                cursor.execute(sql, values)
                conn.commit()

                st.success("Marks saved successfully!")

    finally:
        cursor.close()
        conn.close()