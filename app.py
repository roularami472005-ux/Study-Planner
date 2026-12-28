import streamlit as st
import pandas as pd
from datetime import date
import uuid

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Study Planner",
    page_icon="📘",
    layout="wide"
)

# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #102747;
    color: white;
}

[data-testid="stHeader"] {
    background-color: #102747;
}

/* Text colors */
h1, h2, h3, h4, p, label {
    color: white !important;
}

/* Welcome page */
.welcome-title {
    color: white;
    text-align: center;
    font-size: 46px;
    font-weight: 800;
    margin-top: 100px;
}

.welcome-subtitle {
    color: white;
    text-align: center;
    font-size: 23px;
    margin: 25px 0 40px 0;
}

.welcome-wave {
    text-align: center;
    font-size: 40px;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background-color: #102747 !important;
    color: white !important;
    border: 1px solid #20BFC1 !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    min-height: 42px;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #20BFC1 !important;
    color: white !important;
}

/* Input text */
.stTextInput input,
.stTextArea textarea {
    color: #102747 !important;
    -webkit-text-fill-color: #102747 !important;
    caret-color: #102747 !important;
}

.stTextInput input::placeholder {
    color: #8093A8 !important;
    opacity: 1 !important;
}

/* Input fields */
[data-testid="stTextInput"] input {
    background-color: white !important;
}

[data-testid="stDateInput"] input {
    background-color: white !important;
    color: #102747 !important;
    -webkit-text-fill-color: #102747 !important;
}

/* Form */
[data-testid="stForm"] {
    background-color: #1C3A60;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #315477;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #1C3A60;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #315477;
}

[data-testid="stMetricLabel"] {
    color: white !important;
}

[data-testid="stMetricValue"] {
    color: white !important;
}

/* Select boxes */
[data-baseweb="select"] {
    background-color: white !important;
}

[data-baseweb="select"] * {
    color: #102747 !important;
}

/* Table */
[data-testid="stDataFrame"] {
    border: 1px solid #315477;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #315477;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "page" not in st.session_state:
    st.session_state.page = "welcome"


# ==========================================
# PRIORITY CLASSIFICATION
# ==========================================

def get_priority(important, urgent):

    if important == "Yes" and urgent == "Yes":
        return "High"

    elif important == "Yes" and urgent == "No":
        return "High"

    elif important == "No" and urgent == "Yes":
        return "High"

    else:
        return "Low"


# ==========================================
# WELCOME PAGE
# ==========================================

if st.session_state.page == "welcome":

    st.markdown(
        '<div class="welcome-wave">👋</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="welcome-title">'
        'Welcome to Study Planner'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="welcome-subtitle">'
        'Make every study session count'
        '</div>',
        unsafe_allow_html=True
    )

    left, center, right = st.columns([1, 2, 1])

    with center:

        if st.button(
            "Start Planning",
            use_container_width=True
        ):
            st.session_state.page = "dashboard"
            st.rerun()


# ==========================================
# DASHBOARD
# ==========================================

else:

    tasks = st.session_state.tasks

    total_subjects = len(set(
        task["subject"].strip().lower()
        for task in tasks
    ))

    total_tasks = len(tasks)

    completed_tasks = sum(
        1 for task in tasks
        if task["completed"]
    )

    pending_tasks = total_tasks - completed_tasks

    progress = (
        completed_tasks / total_tasks
        if total_tasks > 0 else 0
    )

    st.title("Study Planner")

    # --------------------------------------
    # STATISTICS
    # --------------------------------------

    st.header("Your Academic Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Subjects", total_subjects)
    c2.metric("Total Tasks", total_tasks)
    c3.metric("Pending", pending_tasks)
    c4.metric("Completed", completed_tasks)

    st.divider()

    # --------------------------------------
    # PROGRESS
    # --------------------------------------

    st.subheader("Your Study Progress")

    st.progress(progress)

    st.write(
        f"{progress * 100:.0f}% of your tasks completed"
    )

    st.divider()

    # --------------------------------------
    # TWO-COLUMN LAYOUT
    # --------------------------------------

    left_col, right_col = st.columns(
        [1, 1.8],
        gap="large"
    )

    # ======================================
    # LEFT: ADD TASK
    # ======================================

    with left_col:

        st.subheader("Add Task")

        with st.form(
            "add_task_form",
            clear_on_submit=True
        ):

            subject = st.text_input(
                "Subject Name",
                placeholder="e.g. Python"
            )

            task_name = st.text_input(
                "Task Name",
                placeholder="e.g. Assignment 1"
            )

            due_date = st.date_input(
                "Due Date",
                value=date.today()
            )

            important = st.selectbox(
                "Is this task important?",
                ["Yes", "No"]
            )

            urgent = st.selectbox(
                "Is this task urgent?",
                ["Yes", "No"]
            )

            add_button = st.form_submit_button(
                "Add Task",
                use_container_width=True
            )

            if add_button:

                if subject.strip() and task_name.strip():

                    # Reuse the existing subject name
                    existing_subject = next(
                        (
                            task["subject"]
                            for task in st.session_state.tasks
                            if task["subject"].strip().lower()
                            == subject.strip().lower()
                        ),
                        subject.strip()
                    )

                    new_task = {
                        "id": str(uuid.uuid4()),
                        "subject": existing_subject,
                        "task": task_name.strip(),
                        "due_date": due_date,
                        "priority": get_priority(
                            important,
                            urgent
                        ),
                        "completed": False
                    }

                    st.session_state.tasks.append(new_task)

                    st.success("Task added successfully!")
                    st.rerun()

                else:

                    st.warning(
                        "Please enter the subject and task name."
                    )

    # ======================================
    # RIGHT: TASK TABLE
    # ======================================

    with right_col:

        st.subheader("Your Tasks")

        if tasks:

            priority_order = {
                "High": 1,
                "Low": 2
            }

            # Separate pending and completed tasks
            pending_list = [
                task for task in tasks
                if not task["completed"]
            ]

            completed_list = [
                task for task in tasks
                if task["completed"]
            ]

            # Sort pending tasks by priority and due date
            sorted_pending = sorted(
                pending_list,
                key=lambda task: (
                    priority_order[task["priority"]],
                    task["due_date"]
                )
            )

            # Completed tasks appear after pending tasks
            sorted_tasks = sorted_pending + completed_list

            # Assign dynamic actions
            for index, task in enumerate(sorted_pending):

                if index == 0:
                    task["action"] = "Do First"

                elif index == 1:
                    task["action"] = "Do Next"

                else:
                    task["action"] = "Do Later"

            # Completed tasks get a completed label
            for task in completed_list:
                task["action"] = "Completed"

            # Group tasks by subject
            grouped_tasks = {}

            for task in sorted_tasks:

                subject_key = task["subject"].strip().lower()

                if subject_key not in grouped_tasks:
                    grouped_tasks[subject_key] = {
                        "subject": task["subject"],
                        "tasks": []
                    }

                grouped_tasks[subject_key]["tasks"].append(task)

            # Display each subject only once
            for group in grouped_tasks.values():

                st.markdown(f"### 📘 {group['subject']}")

                # Table headings
                header = st.columns(
                    [1.2, 1.1, 0.9, 0.9, 0.8]
                )

                headings = [
                    "Task",
                    "Due Date",
                    "Action",
                    "Complete",
                    "Delete"
                ]

                for column, heading in zip(header, headings):
                    column.markdown(f"**{heading}**")

                st.divider()

                # Display tasks under the subject
                for task in group["tasks"]:

                    row = st.columns(
                        [1.2, 1.1, 0.9, 0.9, 0.8]
                    )

                    row[0].write(task["task"])

                    row[1].write(
                        task["due_date"].strftime("%d/%m/%Y")
                    )

                    row[2].write(task["action"])

                    # Complete action
                    with row[3]:

                        if not task["completed"]:

                            if st.button(
                                "Complete",
                                key=f"complete_{task['id']}"
                            ):

                                task["completed"] = True
                                st.rerun()

                        else:

                            st.markdown("✅ Done")

                    # Delete action
                    with row[4]:

                        if st.button(
                            "Delete",
                            key=f"delete_{task['id']}"
                        ):

                            st.session_state.tasks = [
                                item for item in st.session_state.tasks
                                if item["id"] != task["id"]
                            ]

                            st.rerun()

                    st.divider()

        else:

            st.info(
                "No tasks yet. Add your first task!"
            )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div style="
    text-align:center;
    padding:20px;
    color:#FFFFFF;
    font-size:13px;
">
    Study Planner | Plan Better • Study Smarter
</div>
""", unsafe_allow_html=True)
