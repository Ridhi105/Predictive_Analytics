import pandas as pd

def load_data():

    leads = pd.read_csv(
        "data/olist_marketing_qualified_leads_dataset.csv"
    )

    deals = pd.read_csv(
        "data/olist_closed_deals_dataset.csv"
    )

    leads["converted"] = leads["mql_id"].isin(
        deals["mql_id"]
    ).astype(int)

    columns = [
        "origin",
        "landing_page_id",
        "converted"
    ]

    df = leads[columns]

    df.dropna(inplace=True)

    df = pd.get_dummies(
        df,
        columns=["origin", "landing_page_id"]
    )

    return df