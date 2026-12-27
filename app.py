import streamlit as st
import pandas as pd
import plotly.express as px

# =================================
# PAGE SETTINGS
# =================================

st.set_page_config(
    page_title="Smart Money",
    page_icon="💰",
    layout="wide"
)

# =================================
# DESIGN AND COLORS
# =================================

st.markdown("""
<style>

/* Main Background */

.stApp {
    background-color: #596B35;
}

/* Main Text */

.stApp h1,
.stApp h2,
.stApp h3,
.stApp p,
.stApp label,
.stApp span {
    color: white;
}

/* Input Fields */

.stNumberInput input {
    background-color: white !important;
    color: #344126 !important;
    border-radius: 10px;
    border: 2px solid #DCE5CF;
}

/* Input Labels */

.stNumberInput label {
    color: white !important;
    font-weight: bold;
}

/* Buttons */

.stButton > button {
    background-color: #75864D;
    color: white !important;
    border: 2px solid white;
    border-radius: 12px;
    padding: 12px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background-color: #344126;
    border-color: white;
}

/* Metrics */

[data-testid="stMetric"] {
    background-color: #75864D;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid white;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: white !important;
}

/* Dividers */

hr {
    border-color: #DCE5CF;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #344126;
}

</style>
""", unsafe_allow_html=True)


# =================================
# FUNCTIONS
# =================================

def calculate_total(expenses):

    total = 0

    for expense in expenses:
        total += expense

    return total


def calculate_remaining(salary, expenses):

    remaining = salary - expenses

    return remaining


# =================================
# SESSION STATE
# =================================

if "started" not in st.session_state:

    st.session_state.started = False


# =================================
# WELCOME PAGE
# =================================

if not st.session_state.started:

    st.markdown(
        """
        <br><br>
        <h1 style="text-align:center;
        color:white; font-size:45px;">
        💰 Smart Money
        </h1>

        <h2 style="text-align:center;
        color:white;">
        Welcome to Smart Money
        </h2>

        <p style="text-align:center;
        color:white; font-size:20px;">
        Your Personal Financial Assistant
        </p>

        <br>

        <p style="text-align:center;
        color:white; font-size:17px;">
        Manage your money, track your expenses,
        and achieve your savings goals.
        </p>

        <br><br>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        if st.button("🚀 START NOW"):

            st.session_state.started = True

            st.rerun()


# =================================
# MAIN APPLICATION
# =================================

else:

    st.title("💰 Smart Money")

    st.subheader("Your Monthly Financial Dashboard")

    st.write(
        "Enter your income and expenses "
        "to manage your monthly budget."
    )

    st.divider()

    # =================================
    # MONTHLY INCOME
    # =================================

    st.header("1. Monthly Income")

    salary = st.number_input(
        "Enter your monthly salary (JD)",
        min_value=0.0,
        value=0.0,
        step=10.0
    )

    # =================================
    # MONTHLY EXPENSES
    # =================================

    st.header("2. Monthly Expenses")

    col1, col2 = st.columns(2)

    with col1:

        rent = st.number_input(
            "Rent (JD)",
            min_value=0.0,
            step=5.0
        )

        bills = st.number_input(
            "Bills (JD)",
            min_value=0.0,
            step=5.0
        )

        transportation = st.number_input(
            "Transportation (JD)",
            min_value=0.0,
            step=5.0
        )

        installments = st.number_input(
            "Installments (JD)",
            min_value=0.0,
            step=5.0
        )

    with col2:

        food = st.number_input(
            "Food (JD)",
            min_value=0.0,
            step=5.0
        )

        shopping = st.number_input(
            "Shopping (JD)",
            min_value=0.0,
            step=5.0
        )

        entertainment = st.number_input(
            "Entertainment (JD)",
            min_value=0.0,
            step=5.0
        )

        other = st.number_input(
            "Other Expenses (JD)",
            min_value=0.0,
            step=5.0
        )

    # =================================
    # SAVINGS GOAL
    # =================================

    st.header("3. Savings Goal")

    savings_goal = st.number_input(
        "Enter your monthly savings goal (JD)",
        min_value=0.0,
        step=10.0
    )

    st.write("")

    # =================================
    # EXPENSE LIST
    # =================================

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

    # =================================
    # CALCULATE BUDGET
    # =================================

    if st.button("Calculate My Budget 💰"):

        if salary <= 0:

            st.error(
                "Please enter your monthly salary."
            )

        else:

            total_expenses = calculate_total(expenses)

            remaining = calculate_remaining(
                salary,
                total_expenses
            )

            available_after_saving = (
                remaining - savings_goal
            )

            st.divider()

            # =================================
            # FINANCIAL RESULTS
            # =================================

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

            # =================================
            # FINANCIAL ANALYSIS
            # =================================

            if remaining < 0:

                st.error(
                    "Warning! Your expenses are higher "
                    "than your monthly salary."
                )

            else:

                st.success(
                    f"Your remaining balance is "
                    f"{remaining:.2f} JD."
                )

                if available_after_saving >= 0:

                    st.info(
                        f"After your savings goal, "
                        f"you will have "
                        f"{available_after_saving:.2f} JD left."
                    )

                else:

                    st.warning(
                        "Your savings goal is higher "
                        "than your available balance."
                    )

            # =================================
            # SAVINGS PROGRESS
            # =================================

            st.subheader("Savings Goal")

            if savings_goal > 0:

                savings_progress = min(
                    max(remaining / savings_goal, 0),
                    1
                )

                st.progress(savings_progress)

                st.write(
                    f"Your available balance covers "
                    f"{savings_progress * 100:.1f}% "
                    f"of your savings goal."
                )

            else:

                st.write(
                    "Enter a savings goal to track your progress."
                )

            st.divider()

            # =================================
            # EXPENSE CHARTS
            # =================================

            st.header("5. Expense Analysis 📊")

            df = pd.DataFrame({
                "Category": expense_names,
                "Amount": expenses
            })

            df = df[df["Amount"] > 0]

            if not df.empty:

                col1, col2 = st.columns(2)

                # PIE CHART

                with col1:

                    st.subheader("Expenses by Category")

                    fig = px.pie(
                        df,
                        names="Category",
                        values="Amount",
                        hole=0.45,
                        color_discrete_sequence=[
                            "#344126",
                            "#75864D",
                            "#A9BA7C",
                            "#D9E2C5",
                            "#879B5C",
                            "#B7C69A",
                            "#6C8250",
                            "#E3EAD7"
                        ]
                    )

                    fig.update_layout(
                        paper_bgcolor="#596B35",
                        font_color="white"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                # BAR CHART

                with col2:

                    st.subheader("Expense Comparison")

                    fig2 = px.bar(
                        df,
                        x="Category",
                        y="Amount",
                        color="Category",
                        color_discrete_sequence=[
                            "#344126",
                            "#75864D",
                            "#A9BA7C",
                            "#D9E2C5",
                            "#879B5C",
                            "#B7C69A",
                            "#6C8250",
                            "#E3EAD7"
                        ]
                    )

                    fig2.update_layout(
                        paper_bgcolor="#596B35",
                        plot_bgcolor="#596B35",
                        font_color="white",
                        showlegend=False
                    )

                    st.plotly_chart(
                        fig2,
                        use_container_width=True
                    )

                # =================================
                # EXPENSE TABLE
                # =================================

                st.subheader("Expense Details")

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info(
                    "Enter your expenses to see your charts."
                )

            st.divider()

            st.markdown(
                """
                <h3 style="text-align:center;">
                💚 Smart Money
                </h3>

                <p style="text-align:center;">
                Manage Your Money, Build Your Future.
                </p>
                """,
                unsafe_allow_html=True
            )

    # =================================
    # BACK BUTTON
    # =================================

    if st.button("← Back to Welcome Page"):

        st.session_state.started = False

        st.rerun()
