import streamlit as st
from datetime import date
import uuid

# -----------------------------------
# PAGE SETTINGS
# -----------------------------------

st.set_page_config(
    page_title="Study Planner",
    page_icon="📘",
    layout="wide"
)

# -----------------------------------
# COLORS AND DESIGN
# -----------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #102747;
        color: #FFFFFF;
    }

    [data-testid="stHeader"] {
        background-color: #102747;
    }

    [data-testid="stSidebar"] {
        background-color: #102747;
    }

    h1, h2, h3, h4, p, label, span {
        color: #FFFFFF;
    }

    .welcome-title {
        text-align: center;
        color: #FFFFFF;
        font-size: 48px;
        font-weight: bold;
        margin-top: 100px;
    }

    .welcome-subtitle {
        text-align: center;
        color: #FFFFFF;
        font-size: 25px;
        margin-top: 25px;
        margin-bottom: 40px;
    }

    .welcome-wave {
        text-align: center;
        font-size: 42px;
    }

    div.stButton > button {
        background-color: #20BFC1;
        color: #FFFFFF;
        border: none;
        border-radius: 10px;
        font-weight: bold;
        min-height: 42px;
    }

    div.stButton > button:hover {
        background-color: #15999C;
        color: #FFFFFF;
        border: none;
    }

    div[data-testid="stMetric"] {
        background-color: #1C3A60;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #315477;
    }

    div[data-testid="stMetricLabel"] p {
        color: #FFFFFF !important;
    }

    div[data-testid="stMetricValue"] {
        color: #FFFFFF !important;
    }

    div[data-testid="stForm"] {
        background-color: #1C3A60;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #315477;
    }

    /* NAVY TEXT INSIDE INPUT FIELDS */
    .stTextInput input,
    .stTextArea textarea {
        color: #102747 !important;
        -webkit-text-fill-color: #102747 !important;
        caret-color: #102747 !important;
    }

    .stTextInput input::placeholder,
    .stTextArea textarea::placeholder {
        color: #8093A8 !important;
        opacity: 1 !important;
    }

    [data-baseweb="select"] {
        background-color: #1C3A60;
    }

    [data-testid="stDataFrame"] {
        border-radius: 10px;
    }

    hr {
        border-color: #315477;
    }

    .task-card {
        background-color: #1C3A60;
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #315477;
        margin-bottom: 10px;
    }

    .muted-text {
        color: #B9D0E5;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------
# SESSION DATA
# -----------------------------------

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "page" not in st.session_state:
    st.session_state.page = "welcome"

# -----------------------------------
# PRIORITY CLASSIFICATION
# -----------------------------------

def get_priority(important, urgent):

    if important == "Yes" and urgent == "Yes":
        return "Do First"

    elif important == "Yes" and urgent == "No":
        return "Schedule"

    elif important == "No" and urgent == "Yes":
        return "Quick Tasks"

    else:
        return "Low Priority"

# -----------------------------------
# WELCOME PAGE
# -----------------------------------

if st.session_state.page == "welcome":

    st.markdown(
        '<div class="welcome-wave">👋</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="welcome-title">Welcome to Study Planner</div>',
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
        if st.button("Start Planning", use_container_width=True):
            st.session_state.page = "dashboard"
            st.rerun()

# -----------------------------------
# MAIN DASHBOARD
# -----------------------------------

else:

    tasks = st.session_state.tasks

    total_subjects = len(set(
        task["subject"].strip().lower()
        for task in tasks
    ))

    total_tasks = len(tasks)

    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )

    pending_tasks = total_tasks - completed_tasks

    progress = (
        completed_tasks / total_tasks
        if total_tasks > 0 else 0
    )

    st.title("Study Planner")

    # -----------------------------------
    # DASHBOARD METRICS
    # -----------------------------------

    st.header("Your Academic Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Subjects", total_subjects)
    c2.metric("Total Tasks", total_tasks)
    c3.metric("Pending", pending_tasks)
    c4.metric("Completed", completed_tasks)

    st.divider()

    # -----------------------------------
    # PROGRESS
    # -----------------------------------

    st.subheader("Your Study Progress")

    st.progress(progress)

    st.write(f"{progress * 100:.0f}% of your tasks completed")

    st.divider()

    # -----------------------------------
    # ADD TASK AND TASK TABLE
    # -----------------------------------

    left_col, right_col = st.columns([1, 1.7], gap="large")

    # -----------------------------------
    # LEFT SIDE: ADD TASK
    # -----------------------------------

    with left_col:

        st.subheader("Add Task")

        with st.form("add_task_form", clear_on_submit=True):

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

                    priority = get_priority(
                        important,
                        urgent
                    )

                    new_task = {
                        "id": str(uuid.uuid4()),
                        "subject": subject.strip(),
                        "task": task_name.strip(),
                        "due_date": due_date,
                        "important": important,
                        "urgent": urgent,
                        "priority": priority,
                        "completed": False
                    }

                    st.session_state.tasks.append(new_task)

                    st.success("Task added successfully!")
                    st.rerun()

                else:
                    st.warning("Please enter the subject and task name.")

    # -----------------------------------
    # RIGHT SIDE: TASKS
    # -----------------------------------

    with right_col:

        st.subheader("Your Tasks")

        search_text = st.text_input(
            "Search tasks or subjects",
            placeholder="Search here..."
        )

        if tasks:

            filtered_tasks = [
                task for task in tasks
                if search_text.lower() in
                (task["subject"] + " " + task["task"]).lower()
            ]

            priority_order = {
                "Do First": 1,
                "Schedule": 2,
                "Quick Tasks": 3,
                "Low Priority": 4
            }

            filtered_tasks.sort(
                key=lambda task: (
                    task["completed"],
                    priority_order[task["priority"]],
                    task["due_date"]
                )
            )

            if not filtered_tasks:
                st.info("No matching tasks found.")

            for task in filtered_tasks:

                with st.container(border=True):

                    st.markdown(f"**{task['subject']}**")
                    st.write(task["task"])

                    st.caption(
                        f"Due Date: {task['due_date'].strftime('%d %b %Y')}"
                    )

                    st.caption(
                        f"Priority: {task['priority']}"
                    )

                    if task["completed"]:
                        st.success("Completed")
                    else:
                        st.warning("Pending")

                    action1, action2, action3 = st.columns(3)

                    # COMPLETE BUTTON

                    with action1:

                        if not task["completed"]:

                            if st.button(
                                "Complete",
                                key=f"complete_{task['id']}"
                            ):

                                task["completed"] = True
                                st.rerun()

                        else:
                            st.button(
                                "Completed ✓",
                                key=f"done_{task['id']}",
                                disabled=True
                            )

                    # EDIT BUTTON

                    with action2:

                        with st.popover("Edit"):

                            with st.form(
                                f"edit_form_{task['id']}"
                            ):

                                edited_subject = st.text_input(
                                    "Subject",
                                    value=task["subject"]
                                )

                                edited_task = st.text_input(
                                    "Task",
                                    value=task["task"]
                                )

                                edited_date = st.date_input(
                                    "Due Date",
                                    value=task["due_date"]
                                )

                                edited_important = st.selectbox(
                                    "Important?",
                                    ["Yes", "No"],
                                    index=0 if task["important"] == "Yes" else 1
                                )

                                edited_urgent = st.selectbox(
                                    "Urgent?",
                                    ["Yes", "No"],
                                    index=0 if task["urgent"] == "Yes" else 1
                                )

                                save_edit = st.form_submit_button(
                                    "Save Changes"
                                )

                                if save_edit:

                                    if edited_subject.strip() and edited_task.strip():

                                        task["subject"] = edited_subject.strip()
                                        task["task"] = edited_task.strip()
                                        task["due_date"] = edited_date
                                        task["important"] = edited_important
                                        task["urgent"] = edited_urgent

                                        task["priority"] = get_priority(
                                            edited_important,
                                            edited_urgent
                                        )

                                        st.success("Task updated!")
                                        st.rerun()

                                    else:
                                        st.warning("Fields cannot be empty.")

                    # DELETE BUTTON

                    with action3:

                        if st.button(
                            "Delete",
                            key=f"delete_{task['id']}"
                        ):

                            st.session_state.tasks = [
                                item for item in st.session_state.tasks
                                if item["id"] != task["id"]
                            ]

                            st.rerun()

        else:
            st.info("No tasks yet. Add your first task!")
