
import streamlit as st
import pandas as pd

from db_connection import get_connection

from attendance_operations import attendance_page

from student_operations import (
    add_students,
    view_students,
    delete_students,
    update_students
)

from marks import marks_page


# PAGE CONFIGURATION
st.set_page_config(
    page_title="College Student Management System",
    page_icon="🎓",
    layout="wide"
)


# CUSTOM DARK THEME
st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #E5E7EB;
}

section.main > div {
    padding-top: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #111C30;
    border-right: 1px solid #24344F;
}

h1, h2, h3 {
    color: #F1F5F9 !important;
}

p, label, span {
    color: #CBD5E1;
}

[data-testid="stMetric"] {
    background-color: #17263D;
    border: 1px solid #263B5B;
    padding: 20px;
    border-radius: 14px;
}

.stButton > button {
    background-color: #2563EB;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 8px 18px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #1D4ED8;
}

.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background-color: #17263D;
    color: white;
    border-radius: 8px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #263B5B;
    border-radius: 10px;
}

hr {
    border-color: #263B5B;
}

</style>
""", unsafe_allow_html=True)


# MAIN TITLE
st.title("🎓 College Student Management System")
st.write("Manage college student records easily.")


# SIDEBAR MENU
menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "Dashboard",
        "Add Students",
        "View Students",
        "Search Student",
        "Update Students",
        "Delete Students",
        "Marks Management",
        "Attendance Management"
    ]
)


# ==================================
# DASHBOARD
# ==================================

if menu == "Dashboard":

    st.subheader("📊 Dashboard")

    students = view_students() or []

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Students", len(students))

    with col2:
        departments = set(row[4] for row in students)
        st.metric("Departments", len(departments))

    st.success("Welcome to Student Management System!")

    st.divider()

    # MARKS ANALYTICS

    st.subheader("📊 Student Marks Performance")

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT std_id, subject, marks_obtained, max_marks
            FROM marks
        """)

        marks_data = cursor.fetchall()

        cursor.close()
        conn.close()

        if marks_data:

            marks_df = pd.DataFrame(
                marks_data,
                columns=[
                    "Student ID",
                    "Subject",
                    "Marks",
                    "Maximum Marks"
                ]
            )

            st.bar_chart(
                marks_df,
                x="Student ID",
                y="Marks"
            )

            st.dataframe(
                marks_df,
                use_container_width=True
            )

        else:
            st.info("No marks records available yet.")

    except Exception as e:
        st.error(f"Marks analytics error: {e}")

    st.divider()

    # ATTENDANCE ANALYTICS

    st.subheader("📅 Attendance Analytics")

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT status, COUNT(*)
            FROM attendance
            GROUP BY status
        """)

        attendance_data = cursor.fetchall()

        cursor.close()
        conn.close()

        if attendance_data:

            attendance_df = pd.DataFrame(
                attendance_data,
                columns=["Status", "Count"]
            )

            st.bar_chart(
                attendance_df,
                x="Status",
                y="Count"
            )

            st.dataframe(
                attendance_df,
                use_container_width=True
            )

        else:
            st.info("No attendance records available yet.")

    except Exception as e:
        st.error(f"Attendance analytics error: {e}")


# ==================================
# ADD STUDENTS
# ==================================

elif menu == "Add Students":

    st.subheader("Add New Student")

    with st.form("add_form"):

        name = st.text_input("Student Name")

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=100,
            step=1
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female", "Other"]
        )

        department = st.text_input("Department")
        email = st.text_input("Email")
        phone = st.text_input("Phone Number")

        submit = st.form_submit_button("Add Student")

        if submit:

            try:
                add_students(
                    name,
                    age,
                    gender,
                    department,
                    email,
                    phone
                )

                st.success("Student added successfully!")

            except Exception as e:
                st.error(f"Error: {e}")


# ==================================
# VIEW STUDENTS
# ==================================

elif menu == "View Students":

    st.subheader("All Student Records")

    students = view_students()

    if students:

        df = pd.DataFrame(
            students,
            columns=[
                "ID",
                "Name",
                "Age",
                "Gender",
                "Department",
                "Email",
                "Phone",
                "Created At"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

    else:
        st.info("No student records found.")


# ==================================
# SEARCH STUDENT
# ==================================

elif menu == "Search Student":

    st.subheader("Search Student")

    search_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1
    )

    if st.button("Search"):

        students = view_students()

        result = [
            s for s in students
            if s[0] == search_id
        ]

        if result:

            st.success("Student found!")
            st.write(result[0])

        else:
            st.warning("Student not found.")


# ==================================
# UPDATE STUDENTS
# ==================================

elif menu == "Update Students":

    st.subheader("Update Student Details")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1,
        key="update_id"
    )

    with st.form("update_form"):

        name = st.text_input("New Name")

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=100
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female", "Other"]
        )

        department = st.text_input("Department")
        email = st.text_input("Email")
        phone = st.text_input("Phone")

        submit = st.form_submit_button("Update Student")

        if submit:

            try:
                updated = update_students(
                    student_id,
                    name,
                    age,
                    gender,
                    department,
                    email,
                    phone
                )

                if updated:
                    st.success("Student updated successfully!")

                else:
                    st.warning(
                        "Student ID not found or no details changed."
                    )

            except Exception as e:
                st.error(f"Error: {e}")


# ==================================
# DELETE STUDENTS
# ==================================

elif menu == "Delete Students":

    st.subheader("Delete Students")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1,
        key="delete_id"
    )

    if st.button("Delete Student"):

        try:
            deleted = delete_students(student_id)

            if deleted:
                st.success("Student deleted successfully!")

            else:
                st.warning("Student ID not found.")

        except Exception as e:
            st.error(f"Error: {e}")


# ==================================
# MARKS MANAGEMENT
# ==================================

elif menu == "Marks Management":

    marks_page()


# ==================================
# ATTENDANCE MANAGEMENT
# ==================================

elif menu == "Attendance Management":

    attendance_page()

