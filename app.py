import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Page Settings
# -----------------------------

st.set_page_config(
    page_title="Smart Money",
    page_icon="💰",
    layout="wide"
)

# -----------------------------
# Design and Colors
# -----------------------------

st.markdown("""
<style>
.stApp {
    background-color: #F4F8F7;
}

h1, h2, h3 {
    color: #153B40;
}

.stButton > button {
    background-color: #239B83;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 25px;
}

.stButton > button:hover {
    background-color: #176D60;
    color: white;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E1EBE7;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------
# Functions
# -----------------------------

def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense

    return total


def calculate_remaining(salary, expenses):
    remaining = salary - expenses
    return remaining


# -----------------------------
# Welcome Page
# -----------------------------

if "started" not in st.session_state:
    st.session_state.started = False

if not st.session_state.started:

    st.markdown(
        "<h1 style='text-align:center; color:#176D60;'>"
        "💰 Welcome to Smart Money</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h3 style='text-align:center;'>"
        "Your Personal Financial Assistant</h3>",
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    st.markdown(
        "<p style='text-align:center; font-size:18px;'>"
        "Manage your money, track your expenses, "
        "and achieve your savings goals.</p>",
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        if st.button("🚀 Start Now", use_container_width=True):
            st.session_state.started = True
            st.rerun()


# -----------------------------
# Main Application
# -----------------------------

else:

    st.title("💰 Smart Money")
    st.subheader("Your Monthly Financial Dashboard")

    st.write(
        "Enter your monthly income and expenses "
        "to manage your budget."
    )

    st.divider()

    # User Inputs

    st.header("1. Monthly Income")

    salary = st.number_input(
        "Enter your monthly salary (JD)",
        min_value=0.0,
        value=0.0,
        step=10.0
    )

    st.header("2. Monthly Expenses")

    col1, col2 = st.columns(2)

    with col1:

        rent = st.number_input(
            "Rent (JD)", min_value=0.0, step=5.0
        )

        bills = st.number_input(
            "Bills (JD)", min_value=0.0, step=5.0
        )

        transportation = st.number_input(
            "Transportation (JD)", min_value=0.0, step=5.0
        )

        installments = st.number_input(
            "Installments (JD)", min_value=0.0, step=5.0
        )

    with col2:

        food = st.number_input(
            "Food (JD)", min_value=0.0, step=5.0
        )

        shopping = st.number_input(
            "Shopping (JD)", min_value=0.0, step=5.0
        )

        entertainment = st.number_input(
            "Entertainment (JD)", min_value=0.0, step=5.0
        )

        other = st.number_input(
            "Other Expenses (JD)", min_value=0.0, step=5.0
        )

    st.header("3. Savings Goal")

    savings_goal = st.number_input(
        "How much do you want to save monthly? (JD)",
        min_value=0.0,
        step=10.0
    )

    st.write("")

    # Expense List

    expenses = [
        rent,
        bills,
        transportation,
        installments,
        food,
        shopping,
        entertainment,
        other
    ]

    expense_names = [
        "Rent",
        "Bills",
        "Transportation",
        "Installments",
        "Food",
        "Shopping",
        "Entertainment",
        "Other"
    ]

    # Calculate Button

    if st.button("Calculate My Budget", use_container_width=True):

        if salary <= 0:
            st.error("Please enter your monthly salary.")

        else:

            total_expenses = calculate_total(expenses)

            remaining = calculate_remaining(
                salary, total_expenses
            )

            available_after_saving = remaining - savings_goal

            st.divider()

            st.header("4. Your Financial Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Monthly Salary",
                f"{salary:.2f} JD"
            )

            col2.metric(
                "Total Expenses",
                f"{total_expenses:.2f} JD"
            )

            col3.metric(
                "Remaining Balance",
                f"{remaining:.2f} JD"
            )

            # Financial Messages

            if remaining < 0:

                st.error(
                    "Warning! Your expenses are higher than your salary."
                )

            else:

                st.success(
                    f"You have {remaining:.2f} JD remaining."
                )

                if available_after_saving >= 0:

                    st.info(
                        f"After saving your target, "
                        f"you will have {available_after_saving:.2f} JD left."
                    )

                else:

                    st.warning(
                        "Your savings goal is higher than "
                        "the amount available after expenses."
                    )

            # Savings Progress

            if savings_goal > 0:

                savings_progress = min(
                    max(remaining / savings_goal, 0) * 100,
                    100
                )

                st.subheader("Savings Goal Progress")

                st.progress(int(savings_progress))

                st.write(
                    f"Available balance compared with your "
                    f"savings goal: {savings_progress:.1f}%"
                )

            st.divider()

            # Charts

            st.header("5. Expense Analysis")

            df = pd.DataFrame({
                "Category": expense_names,
                "Amount": expenses
            })

            df = df[df["Amount"] > 0]

            if not df.empty:

                col1, col2 = st.columns(2)

                with col1:

                    st.subheader("Expenses by Category")

                    fig = px.pie(
                        df,
                        names="Category",
                        values="Amount",
                        hole=0.45,
                        color_discrete_sequence=[
                            "#239B83",
                            "#5595D6",
                            "#E5AD55",
                            "#A58BC4",
                            "#E58B83",
                            "#6FA9A0",
                            "#8C9BA5",
                            "#B6C58A"
                        ]
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                with col2:

                    st.subheader("Expense Comparison")

                    fig2 = px.bar(
                        df,
                        x="Category",
                        y="Amount",
                        color="Category",
                        color_discrete_sequence=[
                            "#239B83",
                            "#5595D6",
                            "#E5AD55",
                            "#A58BC4",
                            "#E58B83",
                            "#6FA9A0",
                            "#8C9BA5",
                            "#B6C58A"
                        ]
                    )

                    fig2.update_layout(
                        showlegend=False
                    )

                    st.plotly_chart(
                        fig2,
                        use_container_width=True
                    )

                st.subheader("Expense Details")

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info("Enter your expenses to see your charts.")

            st.divider()

            st.caption(
                "Smart Money | Manage Your Money, Build Your Future 💚"
            )

    if st.button("← Back to Welcome Page"):
        st.session_state.started = False
        st.rerun()
