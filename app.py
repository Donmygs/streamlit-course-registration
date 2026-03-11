import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Course Registration", layout="wide")

# Sidebar Navigation
page = st.sidebar.selectbox(
    "Navigation",
    ["Home", "Course Registration", "Schedule", "Feedback", "About"]
)

# HOME PAGE
if page == "Home":

    st.title(" 🎓 RTU Student Course Registration App")

    st.header("Welcome")
    st.write("This application allows students to register for courses and manage their schedule.")

    st.image("https://www.rtu.edu.ph/wp-content/uploads/2026/01/ADMISSIONS-1024x410.png")

    st.info("Use the sidebar to navigate through the app.")

    st.success("Plan your semester easily!")

    st.warning("Make sure to choose the correct courses before submitting.")

# COURSE REGISTRATION PAGE
elif page == "Course Registration":

    st.title("📚 Course Registration")

    name = st.text_input("Student Name")

    student_id = st.text_input("Student ID")

    year = st.selectbox(
        "Year Level",
        ["1st Year", "2nd Year", "3rd Year", "4th Year"]
    )

    course = st.multiselect(
        "Select Courses",
        ["Programming", "Database Systems", "Networking", "Operating Systems", "Web Development"]
    )

    schedule = st.radio(
        "Preferred Schedule",
        ["Morning", "Afternoon", "Evening"]
    )

    units = st.slider("Maximum Units", 3, 30)

    semester = st.select_slider(
        "Semester",
        ["1st Semester", "2nd Semester", "Summer"]
    )

    study_mode = st.checkbox("Online Class")

    start_date = st.date_input("Semester Start Date")

    start_time = st.time_input("Preferred Class Time")

    upload_id = st.file_uploader("Upload Student ID", type=["png","jpg","pdf"])

    notes = st.text_area("Additional Notes")

    progress = st.progress(0)

    if st.button("Register Courses"):

        progress.progress(100)

        st.success("Registration Successful!")

        data = {
            "Name": name,
            "Student ID": student_id,
            "Year": year,
            "Courses": course,
            "Schedule": schedule,
            "Units": units
        }

        st.subheader("Registration Summary")
        st.json(data)

        df = pd.DataFrame([data])

        st.dataframe(df)

        st.balloons()

# SCHEDULE PAGE
elif page == "Schedule":

    st.title("📅 Class Schedule")

    day = st.selectbox(
        "Select Day",
        ["Monday","Tuesday","Wednesday","Thursday","Friday"]
    )

    subject = st.text_input("Subject Name")

    time = st.time_input("Class Time")

    room = st.text_input("Room Number")

    if st.button("Add Schedule"):
        st.success("Schedule Added!")

# FEEDBACK PAGE
elif page == "Feedback":

    st.title("⭐ Feedback")

    rating = st.slider("Rate the registration system",1,5)

    comment = st.text_area("Leave a comment")

    email = st.text_input("Email Address")

    if st.button("Submit Feedback"):
        st.success("Thank you for your feedback!")

# ABOUT PAGE
elif page == "About":

    st.title("📖 About This App")

    st.header("What the App Does")
    st.write(
        "This application allows students to register for courses, choose schedules, "
        "and view their registration summary."
    )

    st.header("Target Users")
    st.write(
        "The main users of this application are university students who need to "
        "register and manage their academic courses."
    )

    st.header("Inputs Collected")
    st.write(
        "- Student name\n"
        "- Student ID\n"
        "- Year level\n"
        "- Selected courses\n"
        "- Preferred schedule\n"
        "- Maximum units\n"
        "- Semester\n"
        "- Student ID upload\n"
        "- Additional notes\n"
        "- Feedback rating and comments"
    )

    st.header("Outputs Displayed")
    st.write(
        "- Registration confirmation\n"
        "- Course registration summary\n"
        "- Data table of registered courses\n"
        "- Visual feedback messages"
    )