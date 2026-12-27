import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="Study Planner", page_icon="📚")

st.title("📚 Study Planner")
st.write("Your smart study schedule planner")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

st.header("Add a New Task")
with st.form("task_form"):
    course = st.text_input("Course Name")
    task = st.text_input("Task or Assignment Name")

    due_date = st.date_input(
        "Due Date",
        value=date.today()
    )

    importance = st.selectbox(
        "Is this task important?",
        ["Yes", "No"]
    )
    urgency = st.selectbox(
        "Is this task urgent?",
        ["Yes", "No"]
    )

    estimated_hours = st.number_input(
        "Estimated Study Hours",
        min_value=0.5,
        max_value=24.0,
        value=1.0,
        step=0.5
    )

    available_hours = st.number_input(
        "Available Study Hours Per Day",
        min_value=1,
        max_value=24,
        value=3
    )

    submitted = st.form_submit_button("Add Task")

    if submitted:
        if course.strip() and task.strip():
            if importance == "Yes" and urgency == "Yes":
                priority = "Do First"
            elif importance == "Yes" and urgency == "No":
                priority = "Schedule"
            elif importance == "No" and urgency == "Yes":
                priority = "Quick Tasks"
            else:
                priority = "Low Priority"

            st.session_state.tasks.append({
                "Course": course,
                "Task": task,
                "Due Date": due_date,
                "Importance": importance,
                "Urgency": urgency,
                "Estimated Hours": estimated_hours,
                "Priority": priority
            })

            st.success("Task added successfully!")
        else:
            st.warning("Please enter the course and task names.")

st.divider()

st.header("📋 Your Study Tasks")

if st.session_state.tasks:
    df = pd.DataFrame(st.session_state.tasks)

    priority_order = {
        "Do First": 1,
        "Schedule": 2,
        "Quick Tasks": 3,
        "Low Priority": 4
    }

    df["Order"] = df["Priority"].map(priority_order)

    df = df.sort_values(
        by=["Order", "Due Date"]
    )

    st.dataframe(
        df.drop(columns=["Order"]),
        use_container_width=True,
        hide_index=True
    )

    st.header("📅 Suggested Study Plan")

    remaining_hours = available_hours
    selected_tasks = []

    for item in df.to_dict("records"):
        hours = item["Estimated Hours"]

        if hours <= remaining_hours:
            selected_tasks.append({
                "Course": item["Course"],
                "Task": item["Task"],
                "Priority": item["Priority"],
                "Study Hours": hours
            })
            remaining_hours -= hours

    if selected_tasks:
        st.write("Suggested tasks for your available study time:")
        st.dataframe(
            pd.DataFrame(selected_tasks),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No tasks fit within your available study hours.")

    if st.button("Clear All Tasks"):
        st.session_state.tasks = []
        st.rerun()

else:
    st.info("No tasks added yet. Start by entering your first task!")
