# Credit Card Fraud Detection

## 1. Project Overview

This project uses Machine Learning techniques to detect fraudulent credit card transactions.

The main objective is to classify transactions as legitimate or fraudulent while minimizing undetected fraud.

## 2. Dataset

The project uses the Credit Card Fraud Detection dataset.

- Total transactions: 284,807
- Legitimate transactions: 284,315
- Fraudulent transactions: 492
- Target variable: `Class`
  - `0`: Legitimate
  - `1`: Fraudulent

The dataset is highly imbalanced, as fraudulent transactions represent a very small percentage of the total transactions.

## 3. Project Structure

```text
credit_card_fraud/
├── data/
│   └── creditcard.csv
├── models/
│   └── model.pkl
├── notebooks/
│   └── frauddetection.ipynb
├── reports/
│   └── experiments.md
├── src/
│   ├── __init__.py
│   └── data_prep.py
├── train.py
├── predict.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 4. Models and Results

Three Machine Learning models were evaluated:

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Decision Tree

The models were evaluated using Accuracy, Precision, Recall, and F1-score.

### Best Test Results

| Model | Configuration | Accuracy | Precision | Recall | F1-score |
|---|---|---:|---:|---:|---:|
| KNN | Scaling, K=5 | 99.94% | 95.59% | 68.42% | 79.75% |
| Logistic Regression | Threshold=0.3 | 99.92% | 83.56% | 64.21% | 72.62% |
| Decision Tree | max_depth=5 | 99.93% | 88.16% | 70.53% | 78.36% |

### Key Findings

- Feature scaling significantly improved KNN performance.
- Decision Tree achieved the highest mean F1-score in the reported experiments.
- Accuracy alone is not sufficient for evaluating fraud detection models because the dataset is highly imbalanced.
- Precision and Recall are important for balancing fraud detection and false alarms.

For detailed experimental results and analysis, see [experiments.md](reports/experiments.md).

## 5. Final Model

The current training script uses a Decision Tree Classifier with a maximum depth of 5.

The model is saved using Joblib and can be loaded for future predictions.

## 6. Installation and Usage

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Train the Model

Run the following command from the project root directory:

```bash
python train.py
```

The trained model will be saved in:

```text
models/model.pkl
```

### Make Predictions

Run:

```bash
python predict.py
```

Provide a JSON object containing all required transaction features.

Example output:

```json
{
  "prediction": 1,
  "is_fraud": true
}
```

## 7. Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib

## 8. Conclusion

This project demonstrates the application of Machine Learning to credit card fraud detection.

The experiments highlight the importance of handling imbalanced datasets, applying feature scaling, and selecting appropriate evaluation metrics.

Both scaled KNN and Decision Tree achieved strong results in the experiments. Ultimately, the Decision Tree model was selected as the final model.

