import pandas as pd



def clean(df):

    if not df.empty:

        df["Amount"]=pd.to_numeric(
            df["Amount"],
            errors="coerce"
        ).fillna(0)


    return df




def get_summary(income,df):

    df=clean(df)


    expenses=df["Amount"].sum()


    balance=income-expenses


    return income,expenses,balance




def category_spending(df):

    df=clean(df)


    return df.groupby(
        "Category"
    )["Amount"].sum()





def overspending_analysis(income,df):


    result=[]


    data=category_spending(df)


    for cat,value in data.items():

        percent=(value/income)*100


        if percent>30:

            result.append(
                f"You spent {percent:.1f}% of income on {cat}"
            )


    return result




def recommend_budget(income):


    return {

        "Food":income*0.20,

        "Travel":income*0.10,

        "Shopping":income*0.10,

        "Bills":income*0.20,

        "Entertainment":income*0.10,

        "Savings":income*0.30

    }




def savings_goal(amount,months):

    return amount/months




def financial_health_score(
        income,
        expenses
):


    if income==0:
        return 0


    saving=income-expenses


    rate=(saving/income)*100


    score=50+(rate/2)


    return int(
        max(0,min(score,100))
    )