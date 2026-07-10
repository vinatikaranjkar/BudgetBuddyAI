import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import os


from expense_parser import extract_expense

from finance_utils import (
    get_summary,
    category_spending,
    overspending_analysis,
    recommend_budget,
    savings_goal,
    financial_health_score
)



# ------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------


st.set_page_config(
    page_title="BudgetBuddy AI",
    page_icon="💰",
    layout="wide"
)



# ------------------------------------------------
# CUSTOM CSS
# ------------------------------------------------


st.markdown(
    """
<style>

.main{
    background-color:#f5f7fb;
}


h1{
    color:#1f4e79;
}


div[data-testid="metric-container"]{

    background:white;

    padding:20px;

    border-radius:15px;

    box-shadow:0px 4px 10px rgba(0,0,0,0.1);

}


.stButton button{

    width:100%;

    border-radius:10px;

    height:45px;

}


</style>

""",
unsafe_allow_html=True
)



# ------------------------------------------------
# TITLE
# ------------------------------------------------


st.title("💰 BudgetBuddy AI")

st.subheader(
    "Your Personal AI Finance Coach"
)


st.write(
    "Track expenses, manage budgets and improve savings habits using AI."
)



# ------------------------------------------------
# DATA FILE
# ------------------------------------------------


FILE_PATH="data/expenses.csv"



if not os.path.exists("data"):

    os.makedirs("data")



if not os.path.exists(FILE_PATH):

    df=pd.DataFrame(
        columns=[
            "Date",
            "Description",
            "Amount",
            "Category"
        ]
    )

    df.to_csv(
        FILE_PATH,
        index=False
    )



df=pd.read_csv(FILE_PATH)



if not df.empty:

    df["Amount"]=pd.to_numeric(
        df["Amount"],
        errors="coerce"
    ).fillna(0)





# ------------------------------------------------
# SIDEBAR
# ------------------------------------------------


st.sidebar.title(
    "📌 Menu"
)



page=st.sidebar.radio(

    "Select Option",

    [

        "Dashboard",

        "Add Expense",

        "Budget Recommendation",

        "Savings Goal Planner",

        "Financial Health Score"

    ]

)



income=st.sidebar.number_input(

    "💵 Monthly Income",

    min_value=0,

    value=30000,

    step=1000

)





# =================================================
# DASHBOARD
# =================================================


if page=="Dashboard":


    st.header(
        "📊 Financial Dashboard"
    )



    total_income,total_expenses,balance=get_summary(
        income,
        df
    )



    col1,col2,col3=st.columns(3)



    with col1:

        st.metric(
            "💵 Income",
            f"₹{total_income:,.0f}"
        )



    with col2:

        st.metric(
            "💸 Expenses",
            f"₹{total_expenses:,.0f}"
        )



    with col3:

        st.metric(
            "💰 Balance",
            f"₹{balance:,.0f}"
        )



    st.divider()



    if not df.empty:



        st.subheader(
            "📌 Category Spending"
        )



        category_data=category_spending(
            df
        )



        pie=px.pie(

            values=category_data.values,

            names=category_data.index,

            title="Expense Distribution"

        )


        st.plotly_chart(
            pie,
            use_container_width=True
        )
        # ------------------------------------------------
        # AI Budget Saving Tips
        # ------------------------------------------------

        st.divider()

        st.subheader("💡 AI Smart Budget Tips")

        # Personalized tips based on income
        tips = []

        if income < 20000:
            tips = [
        "💰 Follow the 50-30-20 budgeting rule as much as possible.",
        "🍱 Cook meals at home instead of ordering food frequently.",
        "🚌 Use public transport to reduce travel expenses.",
        "🚫 Avoid impulse shopping and unnecessary online purchases.",
        "💵 Try to save at least 10% of your monthly income."
        ]

        elif income < 50000:
            tips = [
        "💰 Save at least 20% of your monthly income.",
        "📱 Review and cancel unused subscriptions.",
        "🎯 Set monthly spending limits for shopping and entertainment.",
        "🏦 Build an emergency fund equal to 3–6 months of expenses.",
        "📊 Track expenses every week to stay within budget."
        ]

        else:
            tips = [
        "📈 Invest surplus savings in mutual funds or SIPs.",
        "🏦 Maintain an emergency fund of at least 6 months of expenses.",
        "💳 Use credit cards responsibly and pay bills on time.",
        "📊 Diversify your investments for long-term growth.",
        "💰 Increase your savings percentage whenever your income increases."
        ]

        for tip in tips:
            st.success(tip)

        # ------------------------------------------------
        # General Money Saving Tips
        # ------------------------------------------------

        st.divider()

        st.subheader("🌟 General Money Saving Tips")

        general_tips = [
        "✅ Track every expense regularly.",
        "✅ Create a monthly budget before spending.",
        "✅ Save first, spend later.",
        "✅ Compare prices before making purchases.",
        "✅ Avoid unnecessary EMI and debt.",
        "✅ Keep separate accounts for savings and expenses.",
        "✅ Review your budget every month.",
        "✅ Set financial goals and monitor your progress."
        ]

        for tip in general_tips:
            st.info(tip)


        st.subheader(
            "📈 Spending Trend"
        )



        chart=px.bar(

            df,

            x="Category",

            y="Amount",

            color="Category",

            title="Expenses by Category"

        )


        st.plotly_chart(
            chart,
            use_container_width=True
        )



        st.subheader(
            "⚠ Overspending Analysis"
        )



        result=overspending_analysis(
            income,
            df
        )



        if result:


            for r in result:

                st.warning(r)


        else:

            st.success(
                "Excellent! No overspending detected."
            )



    else:


        st.info(
            "No expenses added yet."
        )







# =================================================
# ADD EXPENSE
# =================================================


elif page=="Add Expense":



    st.header(
        "➕ Add Expense"
    )



    st.write(
        "Enter expense in normal language."
    )


    expense_text=st.text_input(

        "Example: Spent 500 on pizza"

    )



    if st.button(
        "Add Expense"
    ):



        if expense_text:



            with st.spinner(
                "🤖 AI analyzing expense..."
            ):



                amount,category=extract_expense(
                    expense_text
                )



            new_data=pd.DataFrame(

                {

                "Date":[
                    datetime.now().date()
                ],

                "Description":[
                    expense_text
                ],

                "Amount":[
                    amount
                ],

                "Category":[
                    category
                ]

                }

            )



            df=pd.concat(

                [

                df,

                new_data

                ],

                ignore_index=True

            )



            df["Amount"]=pd.to_numeric(

                df["Amount"]

            )



            df.to_csv(

                FILE_PATH,

                index=False

            )



            st.success(
                "Expense Added Successfully 🎉"
            )



            st.info(
                f"Amount Added: ₹{amount}"
            )


            st.info(
                f"Category: {category}"
            )



            # Refresh dashboard immediately

            st.rerun()



        else:


            st.error(
                "Please enter expense details."
            )







# =================================================
# BUDGET RECOMMENDATION
# =================================================


elif page=="Budget Recommendation":


    st.header(
        "📋 AI Budget Recommendation"
    )



    budget=recommend_budget(
        income
    )



    budget_df=pd.DataFrame(

        budget.items(),

        columns=[
            "Category",
            "Amount"
        ]

    )



    st.dataframe(
        budget_df,
        use_container_width=True
    )



    fig=px.bar(

        budget_df,

        x="Category",

        y="Amount",

        color="Category",

        title="Recommended Budget"

    )



    st.plotly_chart(
        fig,
        use_container_width=True
    )







# =================================================
# SAVINGS GOAL
# =================================================


elif page=="Savings Goal Planner":


    st.header(
        "🎯 Savings Goal Planner"
    )



    goal=st.text_input(
        "Goal Name"
    )



    amount=st.number_input(
        "Goal Amount",
        min_value=0
    )



    months=st.number_input(
        "Months",
        min_value=1
    )



    if st.button(
        "Calculate"
    ):


        required=savings_goal(
            amount,
            months
        )



        st.success(

            f"You need to save ₹{required:.0f} per month."

        )



        if required <= income*0.3:

            st.success(
                "Goal is achievable 🎉"
            )

        else:

            st.warning(
                "Reduce spending to achieve this goal."
            )







# =================================================
# HEALTH SCORE
# =================================================


elif page=="Financial Health Score":



    st.header(
        "🏆 Financial Health Score"
    )



    expenses=df["Amount"].sum()



    score=financial_health_score(

        income,

        expenses

    )



    st.metric(

        "Financial Score",

        f"{score}/100"

    )



    st.progress(
        score
    )



    if score>=80:

        st.success(
            "Excellent financial habits!"
        )


    elif score>=60:

        st.info(
            "Good financial condition."
        )


    else:

        st.warning(
            "Improve saving and reduce unnecessary expenses."
        )