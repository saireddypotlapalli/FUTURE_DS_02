import pandas as pd

def cohort_retention(df):

    df["Cohort"] = df["tenure"] // 12

    cohort = df.groupby(["Cohort","ChurnFlag"]).size().unstack()

    cohort = cohort.fillna(0)

    retention = cohort.div(cohort.sum(axis=1), axis=0)

    return retention