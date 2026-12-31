# Week 4 – Day 1: Model Evaluation Metrics

## Objective

To train and evaluate a binary classification model using classification metrics, cross-validation, learning curves and MLflow experiment tracking.

## Dataset

Breast Cancer Wisconsin Dataset from Scikit-learn.

- Total samples: 569
- Input features: 30
- Benign samples: 357
- Malignant samples: 212
- Training samples: 455
- Testing samples: 114
- Target encoding: 0 = Benign, 1 = Malignant

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- MLflow
- Joblib
- Jupyter Notebook
- VS Code
- Git and GitHub

## Implementation

1. Dataset loading and exploration.
2. Missing value and duplicate record checks.
3. Binary target encoding.
4. Stratified train-test split.
5. StandardScaler and Logistic Regression pipeline.
6. Classification metric calculation.
7. Confusion Matrix visualization.
8. ROC Curve and AUC analysis.
9. K-Fold and Stratified K-Fold Cross-Validation.
10. Multiple metric evaluation using cross_validate.
11. Learning curve analysis.
12. MLflow experiment tracking.
13. Automated validation using assertions.
14. Model serialization and consistency testing.
15. Evaluation result export and artifact logging.

## Model Evaluation Results

| Metric    |  Score |
| --------- | -----: |
| Accuracy  | 96.49% |
| Precision | 97.50% |
| Recall    | 92.86% |
| F1-Score  | 95.12% |
| ROC-AUC   | 99.60% |

## Confusion Matrix

| Actual / Predicted | Benign | Malignant |
| ------------------ | -----: | --------: |
| Benign             |     71 |         1 |
| Malignant          |      3 |        39 |

The model correctly classified 110 out of 114 test samples.

## Cross-Validation Results

| Method            | Mean Accuracy | Standard Deviation |
| ----------------- | ------------: | -----------------: |
| K-Fold            |        0.9670 |             0.0155 |
| Stratified K-Fold |        0.9736 |             0.0149 |

### Stratified Cross-Validation Metrics

| Metric    | Mean Score | Standard Deviation |
| --------- | ---------: | -----------------: |
| Accuracy  |     0.9736 |             0.0149 |
| Precision |     0.9771 |             0.0280 |
| Recall    |     0.9529 |             0.0399 |
| F1-Score  |     0.9640 |             0.0207 |
| ROC-AUC   |     0.9958 |             0.0047 |

## Learning Curve Analysis

- Training accuracy: 98.79%
- Validation accuracy: 97.36%
- Performance gap: 1.43 percentage points
- Diagnosis: Good Model Fit

The small performance gap suggests good generalization without significant evidence of overfitting or underfitting in this experiment.

## MLflow Experiment Tracking

Experiment Name: W4D1_Model_Evaluation

Run Name: Logistic_Regression_Evaluation

The experiment tracks model parameters, evaluation metrics, cross-validation scores, learning curve results, software versions and model artifacts.

## Validation Tests

All nine assertion-based validation tests passed.

The saved model was successfully reloaded and produced predictions identical to the original trained pipeline.

## AI-Assisted Code Review

Two CIA interactions were conducted using Full Stack Mentor Mode.

Improvements made during the review process:

- Safe target encoding for repeated notebook execution.
- Efficient multiple-metric cross-validation.
- Model serialization and consistency testing.
- Software version and artifact logging.
- Exact MLflow Run ID tracking.

## Project Structure

- model_evaluation_metrics.ipynb
- README.md
- requirements.txt
- .gitignore
- CIA_Review_1.txt
- CIA_Review_2.txt
- self_review_checklist.md
- models/logistic_regression.pkl
- results/evaluation_metrics.csv
- results/cv_comparison.csv
- results/cv_metrics.csv
- screenshots/

## How to Run

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Open model_evaluation_metrics.ipynb in VS Code or Jupyter Notebook and execute all cells sequentially.

To launch the MLflow dashboard:

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5000
```

Open http://localhost:5000 in a browser.

## Conclusion

The Logistic Regression pipeline achieved 96.49% test accuracy and 99.60% ROC-AUC. Cross-validation and learning curve analysis indicate good generalization on the selected dataset.

This project demonstrates classification evaluation, experiment tracking, reproducibility and model validation. It is intended for educational purposes and is not a clinically validated diagnostic system.

## Author

Priyanka Jayakumar

AI/ML Intern – Cynaris Solutions

Week 4 – Day 1
