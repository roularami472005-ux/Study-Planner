from datetime import date, timedelta
import streamlit as st

# Difficulty name, priority points and estimated study time (minutes).
DIFFICULTIES = {
    "Easy": (1, 30),
    "Medium": (2, 60),
    "Hard": (3, 90)
}


def validate_input(subject, task):
    """Check that the required text fields are not empty."""
    return subject.strip() != "" and task.strip() != ""


def add_task(tasks, task_id, subject, task, due_date, difficulty):
    """Add a new task dictionary to the tasks list."""
    new_task = {
        "id": task_id,
        "subject": subject.strip(),
        "task": task.strip(),
        "due_date": due_date,
        "difficulty": difficulty,
        "completed": False
    }
    tasks.append(new_task)
    return new_task


def calculate_priority(task, today):
    """A closer deadline and higher difficulty mean higher priority."""
    days_left = (task["due_date"] - today).days

    if days_left < 0:
        urgency = 5 #نقاط الاستعجال
    elif days_left <= 1:
        urgency = 4
    elif days_left <= 3:
        urgency = 3
    elif days_left <= 7:
        urgency = 2
    else:
        urgency = 1

    difficulty_points = DIFFICULTIES[task["difficulty"]][0]
    return urgency * 3 + difficulty_points #ضربنا الـ urgency بـ 3 عشان نعطي موعد التسليم أهمية أكبر من صعوبة المهمة عند حساب الأولوية.


def sort_tasks(tasks, today): #ترتّب المهام غير المنجزة تنازليًا حسب قيمة الأولوية التي تحسبها دالة priority_key، وتُرجع القائمة بعد ترتيبها.

    pending_tasks = []

    for task in tasks:
        if not task["completed"]:
            pending_tasks.append(task)

    def priority_key(task):
        return calculate_priority(task, today)

    return sorted(pending_tasks, key=priority_key, reverse=True)


def generate_schedule(tasks, daily_hours, start_date):
    """Distribute pending tasks across days without exceeding daily hours."""
    if daily_hours <= 0:
        return []

    daily_minutes = round(daily_hours * 60)
    if daily_minutes <= 0:
        return []

    schedule = []
    study_date = start_date
    minutes_left = daily_minutes

    for task in sort_tasks(tasks, start_date):
        remaining = DIFFICULTIES[task["difficulty"]][1]

        # If a task does not fit today, continue it on the next day.
        while remaining > 0:
            if minutes_left == 0:
                study_date += timedelta(days=1)
                minutes_left = daily_minutes

            allocated = min(remaining, minutes_left)
            schedule.append({
                "Date": study_date,
                "Subject": task["subject"],
                "Task": task["task"],
                "Minutes": allocated,
                "Due date": task["due_date"],
                "Status": "After deadline" if study_date > task["due_date"]
                          else "On time"
            })
            remaining -= allocated
            minutes_left -= allocated

    return schedule


def mark_completed(tasks, task_id, completed):
    """Update the completion status of the selected task."""
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = completed
            return True
    return False


def remove_task(tasks, task_id):
    """Remove a task from the tasks list."""
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return True
    return False


def main():
    st.set_page_config(page_title="Smart Study Planner", page_icon="📚",
                       layout="wide")

    # Streamlit reruns the script after an interaction.
    # Session state keeps tasks while the current session is active.
    if "tasks" not in st.session_state:
        st.session_state.tasks = []
    if "next_id" not in st.session_state:
        st.session_state.next_id = 1
    if "schedule_visible" not in st.session_state:
        st.session_state.schedule_visible = False

    tasks = st.session_state.tasks
    today = date.today()

    st.title("📚 Smart Study Planner")
    st.write("Organize your assignments, study priorities and daily schedule.")

    with st.sidebar:
        st.header("Study preferences")
        daily_hours = st.slider("Available study hours per day", 0.5, 12.0,
                                3.0, 0.5)
        start_date = st.date_input("Schedule start date", value=today,
                                   min_value=today)
        st.caption("Estimated task duration: Easy = 30 min, Medium = 60 min, "
                   "Hard = 90 min.")
        st.caption("Tasks are saved during this browser session only.")

    # A set stores unique subjects; a list stores all task dictionaries.
    subjects = {task["subject"] for task in tasks}
    completed_count = sum(1 for task in tasks if task["completed"])
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Subjects", len(subjects))
    col2.metric("Total tasks", len(tasks))
    col3.metric("Pending", len(tasks) - completed_count)
    col4.metric("Completed", completed_count)

    if tasks:
        st.progress(completed_count / len(tasks),
                    text=f"{completed_count} of {len(tasks)} tasks completed")

    left, right = st.columns([1, 2], gap="large")

    with left:
        st.subheader("Add a task")
        with st.form("new_task", clear_on_submit=False):
            subject = st.text_input("Subject name", placeholder="e.g. Python")
            task_name = st.text_input("Task name",
                                      placeholder="e.g. Assignment 2")
            due_date = st.date_input("Due date", value=today)
            difficulty = st.selectbox("Difficulty", list(DIFFICULTIES))
            submitted = st.form_submit_button("Add task", type="primary",
                                               width="stretch")

        if submitted:
            if not validate_input(subject, task_name):
                st.error("Please enter both a subject and a task name.")
            else:
                add_task(tasks, st.session_state.next_id, subject,
                         task_name, due_date, difficulty)
                st.session_state.next_id += 1
                st.session_state.notice = "Task added successfully!"
                st.rerun()

        if "notice" in st.session_state:
            st.success(st.session_state.pop("notice"))

        if tasks:
            st.subheader("Manage tasks")
            # Use task IDs so two tasks can have the same name.
            task_options = {task["id"]: f'{task["subject"]} - {task["task"]}'
                            for task in tasks}
            selected_id = st.selectbox("Choose a task", list(task_options),
                                       format_func=lambda x: task_options[x])
            selected_task = next(task for task in tasks
                                 if task["id"] == selected_id)

            if selected_task["completed"]:
                if st.button("Mark as pending", width="stretch"):
                    mark_completed(tasks, selected_id, False)
                    st.rerun()
            else:
                if st.button("Mark as completed", width="stretch"):
                    mark_completed(tasks, selected_id, True)
                    st.rerun()

            if st.button("Delete selected task", width="stretch"):
                remove_task(tasks, selected_id)
                st.rerun()

    with right:
        st.subheader("Prioritized tasks")
        pending = sort_tasks(tasks, start_date)
        if pending:
            task_rows = []
            for rank, task in enumerate(pending, start=1):
                task_rows.append({
                    "Priority": rank,
                    "Subject": task["subject"],
                    "Task": task["task"],
                    "Due date": task["due_date"],
                    "Difficulty": task["difficulty"],
                    "Status": "Overdue" if task["due_date"] < today
                              else "Pending"
                })

            st.dataframe(task_rows, hide_index=True, width="stretch")
            st.caption("Closest deadlines are prioritized; harder tasks "
                       "receive higher priority within urgency groups.")
        else:
            st.info("No pending tasks. Add a task to get started.")

        completed_rows = []
        for task in tasks:
            if task["completed"]:
                completed_rows.append({
                    "Subject": task["subject"],
                    "Task": task["task"],
                    "Due date": task["due_date"],
                    "Status": "Completed"
                })

        if completed_rows:
            with st.expander("Completed tasks", expanded=False):
                st.dataframe(completed_rows, hide_index=True,
                             width="stretch")

    st.divider()
    st.subheader("Personalized study schedule")
    if st.button("Generate / Reschedule study plan", type="primary",
                 disabled=not pending):
        st.session_state.schedule_visible = True

    if st.session_state.schedule_visible:
        # Recompute from pending tasks whenever the user changes the inputs.
        schedule = generate_schedule(tasks, daily_hours, start_date)

        if not schedule:
            st.success("No pending tasks to schedule.")
        else:
            late_tasks = any(row["Status"] == "After deadline"
                             for row in schedule)
            if late_tasks:
                st.warning("Some study sessions are scheduled after their "
                           "deadlines. Consider increasing available hours "
                           "or starting earlier.")

            study_days = sorted({row["Date"] for row in schedule})
            for study_day in study_days:
                day_rows = [row for row in schedule if row["Date"] == study_day]
                total_minutes = sum(row["Minutes"] for row in day_rows)
                with st.container(border=True):
                    st.markdown(f"**{study_day.strftime('%A, %d %B %Y')}**")
                    st.caption(f"{total_minutes} of {round(daily_hours * 60)} "
                               "available minutes planned")
                    st.dataframe(day_rows, hide_index=True,
                                 width="stretch")
                    st.progress(total_minutes / round(daily_hours * 60))


if __name__ == "__main__":
    main()
