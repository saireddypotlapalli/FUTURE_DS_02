def calculate_kpis(df):

    total_customers = len(df)

    churn_rate = round(df["ChurnFlag"].mean()*100,2)

    avg_tenure = round(df["tenure"].mean(),2)

    avg_revenue = round(df["MonthlyCharges"].mean(),2)

    total_revenue = round(df["MonthlyCharges"].sum(),2)

    return total_customers, churn_rate, avg_tenure, avg_revenue, total_revenue