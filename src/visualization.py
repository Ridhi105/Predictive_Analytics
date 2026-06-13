import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "data/olist_closed_deals_dataset.csv"
)

df["won_date"] = pd.to_datetime(
    df["won_date"]
)

monthly = (
    df.groupby(
        df["won_date"].dt.to_period("M")
    )
    .size()
)

monthly.index = monthly.index.astype(str)

plt.figure(
    figsize=(12,6)
)

monthly.plot(
    marker="o"
)

plt.title(
    "Monthly Closed Deals Trend"
)

plt.xlabel(
    "Month"
)

plt.ylabel(
    "Number of Deals"
)

plt.grid()

plt.show()