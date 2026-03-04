import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


def train_model(df):

    df_model = df.copy()

    # Encode categorical features
    categorical_cols = df_model.select_dtypes(include="object").columns

    for col in categorical_cols:
        if col != "customerID":
            encoder = LabelEncoder()
            df_model[col] = encoder.fit_transform(df_model[col])

    # Features
    X = df_model.drop(["customerID","Churn","ChurnFlag"], axis=1)

    y = df_model["ChurnFlag"]

    # Train test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    # Improved RandomForest
    model = RandomForestClassifier(
        n_estimators=400,
        max_depth=15,
        min_samples_split=4,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    # Feature importance
    importance = pd.DataFrame({
        "Feature": X.columns,
        "Importance": model.feature_importances_
    }).sort_values(by="Importance", ascending=False)

    return model, accuracy, importance