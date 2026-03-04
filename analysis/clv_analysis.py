def clv_analysis(df):

    avg_clv = df["CLV"].mean()

    clv_by_contract = df.groupby("Contract")["CLV"].mean().reset_index()

    clv_by_internet = df.groupby("InternetService")["CLV"].mean().reset_index()

    return avg_clv, clv_by_contract, clv_by_internet