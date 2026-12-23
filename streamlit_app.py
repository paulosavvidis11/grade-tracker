import streamlit as st

st.set_page_config(page_title="Grade Tracker", page_icon="🎓")
st.title("Grade Tracker")

if "courses" not in st.session_state:
    st.session_state.courses = []
    st.session_state.grades = []
    st.session_state.finished = False

if st.session_state.finished:
    st.success("Session ended. Your course list has been cleared.")
    if st.button("Start again", type="primary"):
        st.session_state.finished = False
        st.rerun()
    st.stop()

courses = st.session_state.courses
grades = st.session_state.grades

st.caption("Each course counts equally. Grades stay in this tab until you refresh or exit.")

with st.form("add_course", clear_on_submit=True):
    left, right = st.columns([2, 1])

    course = left.text_input(
        "Course name",
        placeholder="e.g. Python"
    ).strip()

    grade = right.number_input(
        "Grade (0–10)",
        min_value=0.0,
        max_value=10.0,
        value=None,
        step=0.1,
        placeholder="e.g. 8.5"
    )

    submitted = st.form_submit_button("Add course", type="primary")

if submitted:
    if not course:
        st.warning("Enter a course name.")
    elif grade is None or not 0 <= grade <= 10:
        st.warning("Enter a grade from 0 to 10.")
    else:
        courses.append(course)
        grades.append(grade)

count_box, average_box = st.columns(2)

count_box.metric("Courses", len(courses), border=True)

if grades:
    average = sum(grades) / len(grades)

    average_box.metric(
        "Average grade",
        f"{average:.2f} / 10",
        border=True
    )

    st.subheader("My courses")

    st.dataframe(
        {
            "Course": courses,
            "Grade": grades
        },
        hide_index=True,
        width="stretch",
        column_config={
            "Grade": st.column_config.NumberColumn(format="%.2f")
        }
    )

    if st.button("Undo last entry"):
        courses.pop()
        grades.pop()
        st.rerun()

else:
    average_box.metric("Average grade", "—", border=True)
    st.info("Add your first course to see the table and your average.")

st.divider()

with st.popover("Exit"):
    st.write("End this session and clear all grades?")

    if st.button("Clear grades and exit"):
        courses.clear()
        grades.clear()
        st.session_state.finished = True
        st.rerun()