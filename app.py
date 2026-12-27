import streamlit as st
import pandas as pd
from datetime import date
import uuid

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Study Planner",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# DESIGN COLORS
# --------------------------------------------------

NAVY = "#102A43"
TURQUOISE = "#20B8B5"
LIGHT_BG = "#F3F7FA"
WHITE = "#FFFFFF"
TEXT = "#243B53"
MUTED = "#627D98"

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F3F7FA;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

h1, h2, h3 {
    color: #102A43 !important;
    font-weight: 800 !important;
}

p, label, span {
    color: #243B53;
}

[data-testid="stSidebar"] {
    background-color: #102A43;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.stButton > button {
    background-color: #20B8B5;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 0.55rem 1rem;
    transition: 0.2s;
}

.stButton > button:hover {
    background-color: #159795;
    color: white;
    border: none;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E2EAF0;
    padding: 18px;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(16,42,67,0.04);
}

div[data-testid="stMetricLabel"] {
    color: #627D98;
}

div[data-testid="stMetricValue"] {
    color: #102A43;
    font-weight: 800;
}

div[data-testid="stForm"] {
    background: white;
    padding: 20px;
    border: 1px solid #E2EAF0;
    border-radius: 14px;
}

input, textarea {
    border-radius: 8px !important;
}

div[data-testid="stExpander"] {
    background: white;
    border: 1px solid #E2EAF0;
    border-radius: 12px;
}

hr {
    border-color: #DCE6ED;
}

.small-note {
    color: #627D98;
    font-size: 13px;
}

.welcome-card {
    background: linear-gradient(120deg, #102A43, #174A68);
    padding: 45px 35px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
}

.welcome-card h1 {
    color: white !important;
    font-size: 38px;
}

.welcome-card p {
    color: #D7E9F5 !important;
    font-size: 16px;
}

.task-card {
    background: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #E2EAF0;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "started" not in st.session_state:
    st.session_state.started = False

if "task_subject" not in st.session_state:
    st.session_state.task_subject = ""

if "task_name" not in st.session_state:
    st.session_state.task_name = ""

if "task_date" not in st.session_state:
    st.session_state.task_date = date.today()

if "important" not in st.session_state:
    st.session_state.important = "Yes"

if "urgent" not in st.session_state:
    st.session_state.urgent = "Yes"

if "search_text" not in st.session_state:
    st.session_state.search_text = ""

# --------------------------------------------------
# PRIORITY CLASSIFICATION
# --------------------------------------------------

def get_priority(important, urgent):

    if important == "Yes" and urgent == "Yes":
        return "Do First"

    elif important == "Yes" and urgent == "No":
        return "Schedule"

    elif important == "No" and urgent == "Yes":
        return "Quick Tasks"

    else:
        return "Low Priority"


priority_order = {
    "Do First": 1,
    "Schedule": 2,
    "Quick Tasks": 3,
    "Low Priority": 4
}

# --------------------------------------------------
# ADD TASK
# --------------------------------------------------

def add_task():

    subject = st.session_state.task_subject.strip()
    task_name = st.session_state.task_name.strip()

    if not subject or not task_name:
        st.session_state.form_error = (
            "Please enter both subject and task names."
        )
        return

    priority = get_priority(
        st.session_state.important,
        st.session_state.urgent
    )

    new_task = {
        "id": str(uuid.uuid4()),
        "subject": subject,
        "task": task_name,
        "due_date": st.session_state.task_date,
        "important": st.session_state.important,
        "urgent": st.session_state.urgent,
        "priority": priority,
        "status": "Pending"
    }

    st.session_state.tasks.append(new_task)

    # Clear the input fields after adding
    st.session_state.task_subject = ""
    st.session_state.task_name = ""
    st.session_state.task_date = date.today()
    st.session_state.important = "Yes"
    st.session_state.urgent = "Yes"

    st.session_state.form_error = None
    st.session_state.form_success = True


# --------------------------------------------------
# LANDING PAGE
# --------------------------------------------------

if not st.session_state.started:

    st.markdown("""
    <div class="welcome-card">
        <h1>📚 Welcome to Study Planner</h1>
        <p>Your Smart Study Space</p>
        <p>Plan better. Stay organized. Achieve more.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Make every study session count!")
    st.write(
        "Organize your assignments, manage your priorities, "
        "and keep track of your academic progress in one place."
    )

    st.write("")
    st.write("")

    if st.button("🚀 Start Planning", use_container_width=True):
        st.session_state.started = True
        st.rerun()

    st.markdown(
        "<p class='small-note'>"
        "Study Planner | Plan Your Success"
        "</p>",
        unsafe_allow_html=True
    )

    st.stop()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("# 📚 Study Planner")
    st.markdown("### Your Study Space")
    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "My Tasks",
            "Completed Tasks",
            "My Progress"
        ]
    )

    st.divider()

    st.caption("Plan Better • Study Smarter")

    if st.button("Back to Welcome", use_container_width=True):
        st.session_state.started = False
        st.rerun()

# --------------------------------------------------
# CALCULATE STATISTICS
# --------------------------------------------------

tasks = st.session_state.tasks

total_tasks = len(tasks)

total_subjects = len(
    set(
        item["subject"].strip().lower()
        for item in tasks
    )
)

completed_tasks = sum(
    1 for item in tasks
    if item["status"] == "Completed"
)

pending_tasks = total_tasks - completed_tasks

progress = (
    completed_tasks / total_tasks * 100
    if total_tasks > 0 else 0
)

# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    current_date = date.today()

    if current_date.hour if hasattr(current_date, "hour") else False:
        greeting = "Welcome back!"
    else:
        greeting = "Welcome back!"

    st.markdown(
        f"""
        <div class="welcome-card">
            <h1>Good to see you! 👋</h1>
            <p>{greeting} Ready to achieve your study goals?</p>
            <p>📅 {current_date.strftime("%A, %B %d, %Y")}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("Your Academic Overview")

    # Statistics
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("📚 Total Subjects", total_subjects)
    c2.metric("📝 Total Tasks", total_tasks)
    c3.metric("⏳ Pending", pending_tasks)
    c4.metric("✅ Completed", completed_tasks)

    st.write("")

    # Progress
    st.subheader("Your Study Progress")

    st.progress(int(progress))

    st.markdown(
        f"**{progress:.1f}%** of your tasks completed"
    )

    st.divider()

    # Upcoming deadlines and motivation
    left, right = st.columns([1.4, 1])

    with left:

        st.subheader("📅 Upcoming Deadlines")

        upcoming = [
            item for item in tasks
            if item["status"] == "Pending"
            and item["due_date"] >= current_date
        ]

        upcoming.sort(key=lambda x: x["due_date"])

        if upcoming:

            for item in upcoming[:3]:

                st.markdown(
                    f"""
                    <div class="task-card">
                        <b>{item['task']}</b><br>
                        <span style="color:#627D98;">
                        {item['subject']} |
                        {item['due_date'].strftime('%d %b %Y')}
                        </span><br>
                        <span style="color:#159795;">
                        {item['priority']}
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:
            st.info("No upcoming deadlines. Enjoy your progress!")

    with right:

        st.subheader("💡 Daily Motivation")

        quotes = [
            "Small progress is still progress.",
            "Success starts with a single step.",
            "Stay focused and believe in yourself.",
            "Your future is created by what you do today.",
            "Consistency is the key to success.",
            "Dream big. Study smart. Achieve more.",
            "Every task completed brings you closer to your goal."
        ]

        quote = quotes[current_date.toordinal() % len(quotes)]

        st.info(f"✨ {quote}")

        st.write("")

        st.markdown("### Keep going!")
        st.write(
            "Organize your tasks, focus on your priorities, "
            "and celebrate every achievement."
        )

    st.divider()

    st.subheader("➕ Add a New Task")

    # --------------------------------------------------
    # ADD TASK FORM
    # --------------------------------------------------

    if st.session_state.get("form_success", False):
        st.success("Task added successfully!")
        st.session_state.form_success = False

    if st.session_state.get("form_error"):
        st.error(st.session_state.form_error)

    col_form, col_table = st.columns([0.85, 1.5], gap="large")

    with col_form:

        st.markdown("### Add a Task")

        with st.form("add_task_form"):

            st.text_input(
                "Subject Name",
                placeholder="e.g. Python",
                key="task_subject"
            )

            st.text_input(
                "Task Name",
                placeholder="e.g. Assignment 1",
                key="task_name"
            )

            st.date_input(
                "Due Date",
                min_value=date(2000, 1, 1),
                key="task_date"
            )

            st.selectbox(
                "Is this task important?",
                ["Yes", "No"],
                key="important"
            )

            st.selectbox(
                "Is this task urgent?",
                ["Yes", "No"],
                key="urgent"
            )

            st.form_submit_button(
                "➕ Add Task",
                use_container_width=True,
                on_click=add_task
            )

    with col_table:

        st.markdown("### 📋 Your Tasks")

        search = st.text_input(
            "🔍 Search tasks or subjects",
            placeholder="Search here...",
            key="search_text"
        )

        filtered_tasks = [
            item for item in tasks
            if search.lower() in item["subject"].lower()
            or search.lower() in item["task"].lower()
        ]

        filtered_tasks.sort(
            key=lambda x: (
                x["status"] == "Completed",
                priority_order[x["priority"]],
                x["due_date"]
            )
        )

        if filtered_tasks:

            table_data = []

            for item in filtered_tasks:

                table_data.append({
                    "Subject": item["subject"],
                    "Task": item["task"],
                    "Due Date": item["due_date"].strftime("%d %b %Y"),
                    "Priority": item["priority"],
                    "Status": item["status"]
                })

            st.dataframe(
                pd.DataFrame(table_data),
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No tasks found. Add your first task!")

# --------------------------------------------------
# MY TASKS
# --------------------------------------------------

elif page == "My Tasks":

    st.title("📋 My Tasks")
    st.write("Manage, update, and organize your study tasks.")

    pending_list = [
        item for item in tasks
        if item["status"] == "Pending"
    ]

    pending_list.sort(
        key=lambda x: (
            priority_order[x["priority"]],
            x["due_date"]
        )
    )

    search = st.text_input(
        "🔍 Search tasks",
        placeholder="Enter subject or task name"
    )

    if search:
        pending_list = [
            item for item in pending_list
            if search.lower() in item["subject"].lower()
            or search.lower() in item["task"].lower()
        ]

    if not pending_list:

        st.info("No pending tasks available.")

    else:

        for item in pending_list:

            with st.expander(
                f"📘 {item['subject']} — {item['task']}"
            ):

                st.write(f"**Due Date:** {item['due_date']}")
                st.write(f"**Priority:** {item['priority']}")
                st.write(f"**Important:** {item['important']}")
                st.write(f"**Urgent:** {item['urgent']}")

                col1, col2 = st.columns(2)

                with col1:

                    if st.button(
                        "✅ Complete",
                        key=f"complete_{item['id']}",
                        use_container_width=True
                    ):

                        for task in st.session_state.tasks:

                            if task["id"] == item["id"]:
                                task["status"] = "Completed"

                        st.success("Task completed!")
                        st.rerun()

                with col2:

                    if st.button(
                        "🗑️ Delete",
                        key=f"delete_{item['id']}",
                        use_container_width=True
                    ):

                        st.session_state.tasks = [
                            task for task in st.session_state.tasks
                            if task["id"] != item["id"]
                        ]

                        st.rerun()

    # --------------------------------------------------
    # EDIT TASK
    # --------------------------------------------------

    st.divider()
    st.subheader("✏️ Edit a Task")

    editable_tasks = [
        item for item in tasks
        if item["status"] == "Pending"
    ]

    if editable_tasks:

        selected_id = st.selectbox(
            "Choose a task to edit",
            options=[item["id"] for item in editable_tasks],
            format_func=lambda task_id: next(
                f"{item['subject']} - {item['task']}"
                for item in editable_tasks
                if item["id"] == task_id
            )
        )

        selected_task = next(
            item for item in editable_tasks
            if item["id"] == selected_id
        )

        edit_key = selected_task["id"]

        with st.form(f"edit_form_{edit_key}"):

            new_subject = st.text_input(
                "Subject Name",
                value=selected_task["subject"]
            )

            new_task_name = st.text_input(
                "Task Name",
                value=selected_task["task"]
            )

            new_due_date = st.date_input(
                "Due Date",
                value=selected_task["due_date"]
            )

            new_important = st.selectbox(
                "Important?",
                ["Yes", "No"],
                index=0 if selected_task["important"] == "Yes" else 1
            )

            new_urgent = st.selectbox(
                "Urgent?",
                ["Yes", "No"],
                index=0 if selected_task["urgent"] == "Yes" else 1
            )

            save_edit = st.form_submit_button(
                "Save Changes",
                use_container_width=True
            )

            if save_edit:

                if not new_subject.strip() or not new_task_name.strip():

                    st.error("Subject and task names cannot be empty.")

                else:

                    for item in st.session_state.tasks:

                        if item["id"] == selected_id:

                            item["subject"] = new_subject.strip()
                            item["task"] = new_task_name.strip()
                            item["due_date"] = new_due_date
                            item["important"] = new_important
                            item["urgent"] = new_urgent

                            item["priority"] = get_priority(
                                new_important,
                                new_urgent
                            )

                    st.success("Task updated successfully!")
                    st.rerun()

    else:
        st.info("There are no pending tasks to edit.")

# --------------------------------------------------
# COMPLETED TASKS
# --------------------------------------------------

elif page == "Completed Tasks":

    st.title("✅ Completed Tasks")
    st.write("Celebrate the tasks you have accomplished!")

    completed_list = [
        item for item in tasks
        if item["status"] == "Completed"
    ]

    st.metric("Total Completed Tasks", len(completed_list))

    if completed_list:

        completed_data = []

        for item in completed_list:

            completed_data.append({
                "Subject": item["subject"],
                "Task": item["task"],
                "Due Date": item["due_date"].strftime("%d %b %Y"),
                "Priority": item["priority"],
                "Status": "Completed"
            })

        st.dataframe(
            pd.DataFrame(completed_data),
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Manage Completed Tasks")

        for item in completed_list:

            with st.expander(
                f"✅ {item['subject']} — {item['task']}"
            ):

                st.write(f"Due Date: {item['due_date']}")

                col1, col2 = st.columns(2)

                with col1:

                    if st.button(
                        "↩️ Mark as Pending",
                        key=f"pending_{item['id']}"
                    ):

                        for task in st.session_state.tasks:

                            if task["id"] == item["id"]:
                                task["status"] = "Pending"

                        st.rerun()

                with col2:

                    if st.button(
                        "🗑️ Delete",
                        key=f"completed_delete_{item['id']}"
                    ):

                        st.session_state.tasks = [
                            task for task in st.session_state.tasks
                            if task["id"] != item["id"]
                        ]

                        st.rerun()

    else:
        st.info("You have not completed any tasks yet. Keep going!")

# --------------------------------------------------
# MY PROGRESS
# --------------------------------------------------

elif page == "My Progress":

    st.title("📊 My Study Progress")
    st.write("Track your academic productivity.")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Tasks", total_tasks)
    c2.metric("Completed", completed_tasks)
    c3.metric("Pending", pending_tasks)

    st.divider()

    st.subheader("Overall Completion")

    st.progress(int(progress))

    st.markdown(
        f"### {progress:.1f}% Completed"
    )

    if total_tasks > 0:

        progress_data = pd.DataFrame({
            "Status": ["Completed", "Pending"],
            "Tasks": [completed_tasks, pending_tasks]
        })

        st.bar_chart(
            progress_data.set_index("Status")
        )

        st.subheader("Progress by Subject")

        subject_progress = []

        for subject in sorted(
            set(item["subject"] for item in tasks)
        ):

            subject_tasks = [
                item for item in tasks
                if item["subject"] == subject
            ]

            subject_completed = sum(
                1 for item in subject_tasks
                if item["status"] == "Completed"
            )

            subject_total = len(subject_tasks)

            subject_percentage = (
                subject_completed / subject_total * 100
            )

            subject_progress.append({
                "Subject": subject,
                "Completed": subject_completed,
                "Total Tasks": subject_total,
                "Progress %": round(subject_percentage, 1)
            })

        st.dataframe(
            pd.DataFrame(subject_progress),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Add tasks to start tracking your progress.")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:15px;">
        <p style="color:#627D98; font-size:13px;">
            📚 Study Planner | Plan Better • Study Smarter
        </p>
        <p style="color:#20B8B5; font-size:12px;">
            Your journey to academic success starts here.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
