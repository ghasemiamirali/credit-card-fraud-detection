import joblib
import os

from sklearn.tree import DecisionTreeClassifier
from src.data_prep import load_and_prepare_data


# Load and prepare data
X_train, X_test, y_train, y_test = load_and_prepare_data()  # This line runs the function, and it gets four inputs. 


# Train final model
final_model = DecisionTreeClassifier(
    max_depth=5,
    random_state=42
)

final_model.fit(X_train, y_train)


# Save model
os.makedirs("models", exist_ok=True)

joblib.dump(final_model, "models/model.pkl")

print("Decision Tree model training completed successfully!")