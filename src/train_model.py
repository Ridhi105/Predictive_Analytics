import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from data_preproccessing import load_data

df = load_data()

X = df.drop(
    "converted",
    axis=1
)

y = df["converted"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

accuracy = accuracy_score(
    y_test,
    predictions
)

print(
    f"Accuracy: {accuracy:.2f}"
)

with open(
    "models/model.pkl",
    "wb"
) as f:

    pickle.dump(
        model,
        f
    )

with open(
    "models/columns.pkl",
    "wb"
) as f:

    pickle.dump(
        X.columns,
        f
    )

print("Model Saved Successfully")