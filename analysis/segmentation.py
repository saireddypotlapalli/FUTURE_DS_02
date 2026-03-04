def customer_segments(df):

    segments = df.groupby("Contract").agg({
        "customerID":"count",
        "MonthlyCharges":"mean",
        "tenure":"mean"
    }).reset_index()

    segments.rename(columns={
        "customerID":"Customers"
    }, inplace=True)

    return segments