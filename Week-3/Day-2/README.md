# Week 3 – Day 2: Logistic Regression & Classification

**Name:** Priyanka Jayakumar  
**Internship:** Cynaris Solutions – AI/ML  
**Topic:** Logistic Regression & Classification  
**Date:** 25 December 2026

## 1. Objective

The objective of this task is to understand Logistic Regression and implement binary and multi-class classification using Scikit-learn.

## 2. Tools and Libraries

- Python
- Jupyter Notebook
- VS Code
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Git and GitHub

## 3. Datasets Used

### Breast Cancer Dataset

- Total samples: 569
- Input features: 30
- Target classes: 2
- Malignant (0): 212 samples
- Benign (1): 357 samples
- Training samples: 455
- Testing samples: 114

### Iris Dataset

- Total samples: 150
- Input features: 4
- Target classes: Setosa, Versicolor and Virginica
- Training samples: 120
- Testing samples: 30

## 4. Implementation Steps

1. Loaded and explored the Breast Cancer dataset.
2. Checked missing values and duplicate records.
3. Visualized target class distribution.
4. Performed stratified train-test splitting.
5. Applied StandardScaler without data leakage.
6. Trained the Logistic Regression model.
7. Printed model coefficients and intercept.
8. Evaluated classification performance.
9. Visualized the confusion matrix and ROC curve.
10. Visualized decision boundaries using Iris petal features.
11. Implemented One-vs-Rest and Softmax classification.
12. Compared multi-class classification performance.
13. Reviewed and implemented CIA mentor feedback.

## 5. Binary Classification Results

| Metric    |  Score |
| --------- | -----: |
| Accuracy  | 0.9825 |
| Precision | 0.9861 |
| Recall    | 0.9861 |
| F1-Score  | 0.9861 |
| ROC-AUC   | 0.9954 |

The Logistic Regression model achieved 98.25% accuracy and an ROC-AUC score of 0.9954. The default precision, recall and F1-score represent the benign class.

## 6. Malignant Class Evaluation

| Metric    |  Score |
| --------- | -----: |
| Precision | 0.9762 |
| Recall    | 0.9762 |
| F1-Score  | 0.9762 |

The model achieved 97.62% recall for the malignant class.

## 7. Model Convergence

- Maximum allowed iterations: 1000
- Actual iterations: 19

The model converged within the maximum iteration limit.

## 8. Multi-Class Classification Results

| Model       | Accuracy | Precision | Recall | F1-Score |
| ----------- | -------: | --------: | -----: | -------: |
| One-vs-Rest |   0.9000 |    0.9024 | 0.9000 |   0.8997 |
| Softmax     |   0.9333 |    0.9333 | 0.9333 |   0.9333 |

Precision, recall and F1-score were calculated using macro averaging.

Softmax achieved 93.33% accuracy, while One-vs-Rest achieved 90.00% accuracy on the same test dataset.

## 9. Visualizations

The following visualizations were created:

- Class distribution
- Confusion matrix heatmap
- ROC curve
- Evaluation metrics comparison
- Decision boundary
- Multi-class model comparison

## 10. CIA Mentor Review

Two CIA mentor interactions were completed.

### Interaction 1 – Binary Classification

- Reviewed train-test splitting and feature scaling.
- Confirmed correct implementation without data leakage.
- Reviewed classification metrics and ROC curve.
- Suggested separate malignant class evaluation and convergence checking.

### Interaction 2 – Multi-Class Classification

- Reviewed decision boundary visualization.
- Reviewed One-vs-Rest and Softmax implementation.
- Reviewed macro-averaged metrics and model comparison.
- Suggested named feature selection and explicit plot axis limits.

### Improvements Implemented

- Added malignant class precision, recall and F1-score.
- Added model convergence checking.
- Selected decision boundary features using column names.
- Added axis limits and measurement units.
- Avoided the deprecated multi_class parameter for compatibility with newer Scikit-learn versions.

## 11. Project Structure

```
Day-2/
├── logistic_regression.ipynb
├── README.md
└── screenshots/
    ├── evaluation_metrics.png
    ├── confusion_matrix.png
    ├── roc_curve.png
    ├── decision_boundary.png
    ├── multiclass_comparison.png
    ├── CIA_Review_1.png
    └── CIA_Review_2.png
```

## 12. How to Run

1. Activate the Python virtual environment.
2. Install the required libraries.

```
pip install pandas numpy matplotlib seaborn scikit-learn ipykernel
```

3. Open logistic_regression.ipynb in VS Code.
4. Select the Python kernel.
5. Run all notebook cells.

## 13. Self-Review Checklist

- [x] Dataset loaded successfully.
- [x] Stratified train-test split completed.
- [x] Feature scaling performed without data leakage.
- [x] Logistic Regression model trained successfully.
- [x] Coefficients and intercept displayed.
- [x] Classification metrics calculated.
- [x] Confusion matrix heatmap plotted.
- [x] ROC curve and AUC displayed.
- [x] Decision boundary visualized.
- [x] One-vs-Rest classification completed.
- [x] Softmax classification completed.
- [x] Model comparison table created.
- [x] Two CIA mentor interactions completed.
- [x] CIA feedback implemented.
- [x] Important output evidence saved.
- [x] All notebook cells executed successfully.
- [x] Documentation completed.

## 14. Conclusion

This task provided practical knowledge of Logistic Regression, binary classification, decision boundaries and multi-class classification.

The binary classification model achieved 98.25% accuracy. Softmax performed better than One-vs-Rest on the Iris test dataset.

These results demonstrate the effectiveness of Logistic Regression on the selected educational datasets. Further validation would be required before using such models in real-world applications.
