import pandas as pd
from sklearn.model_selection import train_test_split


def load_and_prepare_data():

    # Load dataset
    df = pd.read_csv("data/creditcard.csv")

    # Remove duplicate rows
    df = df.drop_duplicates().copy()

    # Separate features and target
    X = df.drop("Class", axis=1)  # The Class column is removed, and all remaining columns are used as features (X).
    y = df["Class"]

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    return X_train, X_test, y_train, y_test



