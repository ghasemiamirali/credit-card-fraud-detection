# Model Experiments

## 1. Objective

The objective of these experiments is to compare different Machine Learning models for credit card fraud detection.

The main goal is to identify fraudulent transactions while minimizing false alarms.

## 2. Models

The following Machine Learning models were tested:

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Decision Tree

Different configurations were tested for each model to evaluate their performance.

## 3. Evaluation Metrics

The models were evaluated using the following metrics:

- **Accuracy:** Measures the overall percentage of correct predictions.
- **Precision:** Measures how many transactions predicted as fraudulent were actually fraudulent.
- **Recall:** Measures how many actual fraudulent transactions were correctly detected.
- **F1-score:** Combines Precision and Recall into a single metric.
- **Confusion Matrix:** Shows correct and incorrect predictions for each class.

Since the dataset is highly imbalanced, Accuracy alone is not sufficient. Precision, Recall, and F1-score are particularly important for evaluating fraud detection models.

## 4. Model Comparison

The following table shows the best reported test configuration for each model based on its F1-score.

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

## 5. KNN Experiments

KNN was tested with different values of K, both with and without feature scaling.

### Without Feature Scaling

| K | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| 1 | 99.82% | 42.42% | 14.74% | 21.88% |
| 5 | 99.84% | 100.00% | 2.11% | 4.12% |
| 20 | 99.83% | 0.00% | 0.00% | 0.00% |

### With Feature Scaling

| K | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| 1 | 99.93% | 82.93% | 71.58% | 76.84% |
| 5 | 99.94% | 95.59% | 68.42% | 79.75% |
| 20 | 99.94% | 91.55% | 68.42% | 78.31% |

The results showed that feature scaling significantly improved KNN performance.

Without scaling, KNN achieved poor Recall and F1-scores. After scaling, its performance improved considerably.

The best reported configuration was K=5 with feature scaling, achieving an F1-score of approximately 79.75%.

This demonstrates the importance of feature scaling for distance-based algorithms such as KNN.

## 6. Logistic Regression Experiments

Logistic Regression was evaluated using different classification thresholds.

| Threshold | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| 0.3 | 99.92% | 83.56% | 64.21% | 72.62% |
| 0.5 | 99.91% | 84.62% | 57.89% | 68.75% |
| 0.7 | 99.90% | 84.48% | 51.58% | 64.05% |

Lowering the threshold from 0.5 to 0.3 increased Recall but slightly decreased Precision.

This means the model detected more fraudulent transactions, although it also produced more false positives.

Increasing the threshold to 0.7 reduced Recall because the model became more conservative when classifying transactions as fraudulent.

The threshold of 0.3 achieved the best F1-score among the tested configurations.

## 7. Decision Tree Experiments

Decision Tree was tested using different values of `max_depth` to investigate how tree depth affects model performance.

| max_depth | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| 2 | 99.93% | 83.54% | 69.47% | 75.86% |
| 5 | 99.93% | 88.16% | 70.53% | 78.36% |
| 10 | 99.93% | 89.19% | 69.47% | 78.11% |
| None | 99.90% | 72.04% | 70.53% | 71.28% |

The results showed that changing the maximum tree depth affected the model's performance.

The configuration with `max_depth=5` achieved the highest F1-score among the tested Decision Tree configurations.

Increasing the depth to 10 slightly improved Precision but reduced Recall. Using no maximum depth resulted in a lower F1-score.

These results suggest that limiting the tree depth can help achieve a better balance between Precision and Recall.

The Decision Tree model was also evaluated using different classification thresholds. However, the predictions remained unchanged at thresholds 0.3, 0.5, and 0.7 in the reported experiment.

## 8. Mean Experimental Results

The following table summarizes the mean Precision, Recall, and F1-score reported for each model across the experiments.

| Model | Mean Precision | Mean Recall | Mean F1-score |
|---|---:|---:|---:|
| KNN (Scaled) | 91.57% | 76.46% | 83.18% |
| Logistic Regression | 86.33% | 60.56% | 70.96% |
| Decision Tree | 90.74% | 76.98% | 83.24% |

Decision Tree achieved the highest mean F1-score among the three models, although its mean F1-score was very close to that of scaled KNN.

## 9. Final Model Selection

Based on the experimental results, the Decision Tree model with `max_depth=5` was selected as the final model.

Although scaled KNN achieved a slightly higher F1-score on the reported test results, Decision Tree achieved the highest mean F1-score across the reported experiments.

The selected Decision Tree model also provides a good balance between Precision and Recall.

This model was used in the final training script (`train.py`) and saved as `models/model.pkl`.

## 10. Conclusion

The experiments demonstrated that different Machine Learning models have different strengths when detecting fraudulent credit card transactions.

The main findings were:

- Feature scaling is essential for improving KNN performance.
- Adjusting the classification threshold affects the balance between Precision and Recall in Logistic Regression.
- Controlling the maximum depth of a Decision Tree can improve its performance.
- Accuracy alone can be misleading when working with highly imbalanced datasets.
- Decision Tree achieved the highest mean F1-score among the tested models.

Ultimately, the Decision Tree model with `max_depth=5` was selected as the final model for this project.