import streamlit as st
import pandas as pd
from db_connection import get_connection


def attendance_page():

    st.title("📅 Attendance Management")

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "SELECT std_id, name FROM students"
        )
        students = cursor.fetchall()

        if not students:
            st.warning("No students found.")
            return

        student_options = {
            f"{s[0]} - {s[1]}": s[0]
            for s in students
        }

        st.subheader("Record Student Attendance")

        selected = st.selectbox(
            "Select Student",
            list(student_options.keys())
        )

        std_id = student_options[selected]

        att_date = st.date_input("Attendance Date")

        status = st.selectbox(
            "Attendance Status",
            ["Present", "Absent"]
        )

        if st.button("Save Attendance"):

            sql = """
            INSERT INTO attendance
            (std_id, att_date, status)
            VALUES (%s, %s, %s)
            """

            values = (std_id, att_date, status)

            cursor.execute(sql, values)
            conn.commit()

            st.success("Attendance recorded successfully!")

        st.divider()

        st.subheader("View Attendance Records")

        cursor.execute("""
            SELECT
                a.att_id,
                a.std_id,
                s.name,
                a.att_date,
                a.status
            FROM attendance a
            JOIN students s
            ON a.std_id = s.std_id
            ORDER BY a.att_date DESC
        """)

        records = cursor.fetchall()

        if records:
            df = pd.DataFrame(
                records,
                columns=[
                    "Attendance ID",
                    "Student ID",
                    "Student Name",
                    "Date",
                    "Status"
                ]
            )

            st.dataframe(
                df,
                use_container_width=True
            )
        else:
            st.info("No attendance records found.")

    finally:
        cursor.close()
        conn.close()