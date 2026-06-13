import pickle
import pandas as pd

def predict_conversion(
    origin,
    landing_page_id
):

    with open(
        "models/model.pkl",
        "rb"
    ) as f:

        model = pickle.load(f)

    with open(
        "models/columns.pkl",
        "rb"
    ) as f:

        columns = pickle.load(f)

    data = pd.DataFrame([{
        "origin": origin,
        "landing_page_id": landing_page_id
    }])

    data = pd.get_dummies(data)

    data = data.reindex(
        columns=columns,
        fill_value=0
    )

    prediction = model.predict(data)[0]

    probability = model.predict_proba(data)[0][1]

    return prediction, probability