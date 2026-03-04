import pandas as pd

def load_data():

    df = pd.read_csv("data/churn.csv")

    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

    df = df.dropna()

    df["ChurnFlag"] = df["Churn"].map({"Yes":1,"No":0})

    df["CLV"] = df["MonthlyCharges"] * df["tenure"]

    return df