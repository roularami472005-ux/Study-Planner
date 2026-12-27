import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================
# PAGE SETTINGS
# =====================================

st.set_page_config(
    page_title="Smart Money",
    page_icon="💰",
    layout="wide"
)

# =====================================
# DESIGN AND COLORS
# =====================================

st.markdown("""
<style>

/* Main Background */

.stApp {
    background-color: #4A1028;
}

/* Center headings */

.welcome-title {
    text-align: center;
    color: white;
    font-size: 40px;
    font-weight: bold;
}

.welcome-subtitle {
    text-align: center;
    color: #E8CFD8;
    font-size: 22px;
}

.money-icon {
    text-align: center;
    font-size: 75px;
}

/* All Text */

.stApp h1,
.stApp h2,
.stApp h3,
.stApp p,
.stApp label {
    color: white;
}

/* Input Fields */

.stNumberInput input {
    background-color: white !important;
    color: #4A1028 !important;
    border-radius: 10px;
    border: 2px solid #D9B4C1;
}

/* Input Labels */

.stNumberInput label {
    color: white !important;
    font-weight: bold;
}

/* Buttons */

.stButton > button {
    background-color: #853653;
    color: white !important;
    border: 2px solid #D9B4C1;
    border-radius: 12px;
    padding: 12px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background-color: #A34B6B;
    color: white !important;
}

/* Metrics */

[data-testid="stMetric"] {
    background-color: #702640;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #D9B4C1;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: white !important;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #310B1B;
}

/* Divider */

hr {
    border-color: #D9B4C1;
}

/* Progress Bar */

.stProgress > div > div > div {
    background-color: #D98AA6;
}

/* Dataframe */

[data-testid="stDataFrame"] {
    background-color: white;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# FUNCTIONS
# =====================================

def calculate_total(expenses):

    total = 0

    for expense in expenses:
        total += expense

    return total


def calculate_remaining(salary, expenses):

    remaining = salary - expenses

    return remaining


# =====================================
# SESSION STATE
# =====================================

if "started" not in st.session_state:

    st.session_state.started = False


# =====================================
# WELCOME PAGE
# =====================================

if not st.session_state.started:

    st.write("")
    st.write("")
    st.write("")

    # Welcome Title

    st.markdown("""
    <h1 class="welcome-title">
        Welcome to Smart Money
    </h1>
    """, unsafe_allow_html=True)

    # Subtitle

    st.markdown("""
    <p class="welcome-subtitle">
        Your Financial Assistant
    </p>
    """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    # Money Emoji in Center

    st.markdown("""
    <div class="money-icon">
        💰
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    st.markdown("""
    <p style="
        text-align:center;
        color:#E8CFD8;
        font-size:16px;
    ">
        Manage your money, track your expenses,
        and achieve your savings goals.
    </p>
    """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    # Center Get Started Button

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        if st.button(
            "💰 GET STARTED",
            use_container_width=True
        ):

            st.session_state.started = True

            st.rerun()


# =====================================
# MAIN APPLICATION
# =====================================

else:

    st.title("Your Monthly Financial Dashboard")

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

    if st.button("Calculate My Budget"):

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
            # SAVINGS GOAL ANALYSIS
            # =================================

            st.subheader("Savings Goal Analysis")

            if savings_goal > 0:

                savings_progress = min(
                    max(remaining / savings_goal, 0),
                    1
                )

                st.progress(savings_progress)

                st.write(
                    f"Your remaining balance covers "
                    f"{savings_progress * 100:.1f}% "
                    f"of your savings goal."
                )

            else:

                st.write(
                    "Enter a savings goal to see your analysis."
                )

            st.divider()

            # =================================
            # EXPENSE ANALYSIS
            # =================================

            st.header("5. Expense Analysis")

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
                            "#310B1B",
                            "#702640",
                            "#853653",
                            "#A34B6B",
                            "#C77B94",
                            "#D9A6B8",
                            "#E8CFD8",
                            "#9D526D"
                        ]
                    )

                    fig.update_layout(
                        paper_bgcolor="#4A1028",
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
                            "#310B1B",
                            "#702640",
                            "#853653",
                            "#A34B6B",
                            "#C77B94",
                            "#D9A6B8",
                            "#E8CFD8",
                            "#9D526D"
                        ]
                    )

                    fig2.update_layout(
                        paper_bgcolor="#4A1028",
                        plot_bgcolor="#4A1028",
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

            # =================================
            # FOOTER
            # =================================

            st.markdown("""
            <p style="
                text-align:center;
                color:#E8CFD8;
                font-size:16px;
            ">
                Manage Your Money, Build Your Future.
            </p>
            """, unsafe_allow_html=True)

    # =================================
    # BACK BUTTON
    # =================================

    if st.button("Back to Welcome Page"):

        st.session_state.started = False

        st.rerun()
