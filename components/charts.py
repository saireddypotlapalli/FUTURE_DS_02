import plotly.express as px

def churn_pie(df):

    fig = px.pie(
        df,
        names="Churn",
        title="Customer Churn Distribution",
        color="Churn",
        color_discrete_map={
            "Yes":"#ff4b4b",
            "No":"#22c55e"
        }
    )

    return fig


def retention_heatmap(data):

    fig = px.imshow(
        data,
        text_auto=True,
        color_continuous_scale="Blues",
        title="Cohort Retention Heatmap"
    )

    return fig


def clv_bar(data):

    fig = px.bar(
        data,
        x="Contract",
        y="CLV",
        color="Contract",
        title="Customer Lifetime Value by Contract"
    )

    return fig


def internet_clv_chart(data):

    fig = px.bar(
        data,
        x="InternetService",
        y="CLV",
        color="InternetService",
        title="CLV by Internet Service"
    )

    return fig


def segment_chart(data):

    fig = px.bar(
        data,
        x="Contract",
        y="Customers",
        color="Contract",
        title="Customer Segmentation"
    )

    return fig