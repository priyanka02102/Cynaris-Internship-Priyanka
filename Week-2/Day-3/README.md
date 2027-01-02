# Week 2 Day 3 – Handling Imbalanced Data Using SMOTE

## Objective

To understand class imbalance in machine learning and implement SMOTE (Synthetic Minority Over-sampling Technique) to improve minority-class detection.

## Tools and Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Imbalanced-learn
- Jupyter Notebook
- VS Code
- Git and GitHub
- CIA Assistant

## Dataset Description

A synthetic binary classification dataset was generated using make_classification.

- Total records: 1000
- Numerical features: 5
- Target column: Fraud
- Genuine transactions: 900 (90%)
- Fraudulent transactions: 100 (10%)

## Implementation Steps

1. Created a synthetic imbalanced dataset.
2. Analysed class distribution and missing values.
3. Visualized class imbalance.
4. Performed stratified train-test splitting.
5. Applied StandardScaler to numerical features.
6. Trained a baseline Logistic Regression model.
7. Applied SMOTE only to the training dataset.
8. Trained a second Logistic Regression model using balanced data.
9. Compared both models using evaluation metrics.
10. Visualized model performance and confusion matrices.
11. Performed validation tests.
12. Completed two CIA mentor interactions.

## Class Distribution

| Dataset               | Genuine | Fraud | Total |
| --------------------- | ------: | ----: | ----: |
| Original dataset      |     900 |   100 |  1000 |
| Training before SMOTE |     720 |    80 |   800 |
| Training after SMOTE  |     720 |   720 |  1440 |
| Testing dataset       |     180 |    20 |   200 |

SMOTE generated 640 synthetic minority-class samples.

## Model Performance Comparison

| Metric    | Before SMOTE | After SMOTE |
| --------- | -----------: | ----------: |
| Accuracy  |       97.00% |      93.50% |
| Precision |      100.00% |      62.96% |
| Recall    |       70.00% |      85.00% |
| F1-Score  |       82.35% |      72.34% |
| ROC-AUC   |       96.56% |      96.56% |

## Key Findings

- Fraud detection recall increased from 70% to 85%.
- Detected fraud cases increased from 14 to 17.
- Missed fraud cases decreased from 6 to 3.
- False positive predictions increased from 0 to 10.
- Accuracy, precision and F1-score decreased after SMOTE.
- ROC-AUC remained approximately unchanged.

## Data Leakage Prevention

- The dataset was split before preprocessing.
- StandardScaler was fitted only on training data.
- SMOTE was applied only to training data.
- Both models were evaluated using the same testing dataset.

## CIA Mentor Interactions

### Interaction 1

Reviewed dataset creation, class imbalance analysis, feature scaling and baseline model training.

Improvements implemented:

- Improved variable naming.
- Added predicted class distribution.
- Added ROC-AUC evaluation.
- Documented evaluation metrics.

### Interaction 2

Reviewed SMOTE implementation, sampling strategy, model comparison, data leakage prevention and validation tests.

An additional Average Precision metric was included for evaluating imbalanced classification.

## Challenges and Solutions

Encountered a NameError because the Average Precision variables were not defined in the current notebook session.

Resolved the issue by executing the Average Precision calculation before running the final comparison cell.

## Limitations

- The dataset is synthetic.
- Only Logistic Regression was evaluated.
- Only one train-test split was used.
- The testing dataset contains only 20 fraud cases.
- SMOTE does not guarantee improvement in every evaluation metric.

## Future Improvements

- Use real-world fraud detection datasets.
- Compare different classification algorithms.
- Experiment with different SMOTE sampling ratios.
- Implement stratified cross-validation.

## Conclusion

SMOTE successfully balanced the training dataset and improved minority-class recall from 70% to 85%. However, it also increased false positive predictions and reduced precision and F1-score. The results demonstrate the importance of evaluating multiple metrics instead of relying only on accuracy.

## Self-Review Checklist

- [x] Dataset created and analysed.
- [x] Class imbalance visualized.
- [x] Stratified train-test split implemented.
- [x] Feature scaling completed.
- [x] Baseline model trained.
- [x] SMOTE applied only to training data.
- [x] Balanced model trained.
- [x] Model performance compared.
- [x] Data leakage prevention implemented.
- [x] Validation code executed.
- [x] Two CIA mentor interactions completed.
- [x] CIA feedback implemented.
- [x] Code comments and documentation completed.
- [x] Output screenshots verified.
- [x] Final Git commit completed.
- [x] Code pushed to GitHub.
- [x] Pull request updated.
