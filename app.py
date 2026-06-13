import streamlit as st
import pandas as pd

from src.predict import predict_conversion

st.title(
    "Marketing Lead Conversion Prediction"
)

leads = pd.read_csv(
    "data/olist_marketing_qualified_leads_dataset.csv"
)

origin = st.selectbox(
    "Origin",
    sorted(
        leads["origin"]
        .dropna()
        .unique()
    )
)

landing_page = st.selectbox(
    "Landing Page",
    sorted(
        leads["landing_page_id"]
        .dropna()
        .unique()
    )
)

if st.button(
    "Predict Conversion"
):

    prediction, probability = predict_conversion(
        origin,
        landing_page
    )

    if prediction == 1:

        st.success(
            f"Lead Likely To Convert ✅\n\nProbability: {probability:.2%}"
        )

    else:

        st.error(
            f"Lead Unlikely To Convert ❌\n\nProbability: {probability:.2%}"
        )