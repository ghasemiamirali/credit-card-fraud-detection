import joblib
import json
import pandas as pd

# Load trained model
model = joblib.load("models/model.pkl")


# Define a function to predict whether a transaction is fraudulent (1) or legitimate (0).
def predict_transaction(data):

    prediction = model.predict(data)

    # Return the first prediction because we are predicting one transaction.
    return prediction[0]


def main():

    print ("Enter the information of one transaction:")

    # Read the input as a JSON string and convert it into a Python dictionary.
    input_data = json.loads(input())

    # Convert the input dictionary into a Pandas DataFrame.
    transaction = pd.DataFrame([input_data])

    # Pass the transaction to the trained model and get the prediction.
    prediction = predict_transaction(transaction)

    # Create a dictionary containing the prediction and fraud status.
    result = {
        "prediction": int(prediction),

        # Check if the prediction is 1 (fraud) and convert the result to True or False.
        "is_fraud": bool(prediction == 1)
    }

    # Convert the result dictionary into JSON format and print it.
    print(json.dumps(result))

if __name__ == "__main__":
    main()