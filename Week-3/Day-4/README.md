# Week 3 - Day 4: SVM & KNN — When to Use What

## Objective

To understand, implement and compare Support Vector Machine (SVM) and K-Nearest Neighbors (KNN) classification algorithms using the Iris dataset.

## Dataset

- Dataset: Iris Dataset
- Source: Scikit-learn
- Total samples: 150
- Number of features: 4
- Number of classes: 3

### Features

- Sepal length
- Sepal width
- Petal length
- Petal width

### Target Classes

- Setosa
- Versicolor
- Virginica

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- MLflow
- Jupyter Notebook

## Implementation Steps

1. Load and understand the Iris dataset.
2. Perform exploratory data analysis.
3. Check missing values and duplicates.
4. Split the dataset into training and testing sets.
5. Apply feature scaling using StandardScaler.
6. Train the SVM classification model.
7. Train the KNN classification model.
8. Evaluate and compare model performance.
9. Perform hyperparameter tuning using GridSearchCV.
10. Apply five-fold StratifiedKFold cross-validation.
11. Track model parameters and metrics using MLflow.
12. Perform model testing and validation.
13. Implement improvements based on CIA feedback.

## Evaluation Metrics

- Accuracy
- Precision
- Recall
- Weighted F1-score
- Macro F1-score
- Confusion matrix
- Cross-validation accuracy

The model evaluation results and visualizations are available in the notebook and screenshots folder.

## SVM vs KNN

| Feature              | SVM                                | KNN                                        |
| -------------------- | ---------------------------------- | ------------------------------------------ |
| Working principle    | Finds an optimal decision boundary | Uses nearest data points                   |
| Feature scaling      | Important                          | Important                                  |
| Training             | Learns a decision boundary         | Stores training samples                    |
| Prediction           | Uses learned decision boundary     | Calculates distances                       |
| Important parameters | C, kernel, gamma                   | Number of neighbors, weights, metric       |
| Suitable for         | Complex classification boundaries  | Smaller datasets with meaningful distances |

## Hyperparameter Tuning

GridSearchCV was used to identify suitable hyperparameters for both models.

### SVM Parameters

- C: 0.1, 1, 10, 100
- Kernel: linear, rbf
- Gamma: scale, auto (RBF kernel only)

### KNN Parameters

- Number of neighbors: 3, 5, 7, 9, 11
- Weights: uniform, distance
- Metric: euclidean, manhattan

## MLflow Experiment Tracking

Experiment Name: W3D4_SVM_KNN_Comparison

Tracked information:

- Model name
- Best hyperparameters
- Baseline accuracy
- Tuned accuracy
- Cross-validation score

## Model Testing

The following tests were performed:

- Prediction count validation
- Valid target class validation
- Minimum accuracy validation
- New sample prediction
- Tuned model validation

## CIA Review and Improvements

Two CIA reviews were completed using Full Stack Mentor Mode.

Improvements implemented:

- Added macro-averaged F1-score.
- Removed redundant SVM hyperparameter combinations.
- Implemented explicit StratifiedKFold cross-validation.
- Added tuned model validation tests.
- Verified data leakage prevention.

## How to Run

1. Activate the Python virtual environment.
2. Install the required libraries.
3. Open svm_knn_classification.ipynb in VS Code.
4. Select the correct Python kernel.
5. Run all notebook cells in order.

To view the MLflow dashboard, run the following command from the Day-4 directory:

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5000
```

Open http://localhost:5000 in the browser.

## Learning Outcomes

- Understood the working principles of SVM and KNN.
- Learned the importance of feature scaling.
- Compared classification model performance.
- Performed hyperparameter tuning and cross-validation.
- Learned experiment tracking using MLflow.
- Improved code quality through AI-assisted reviews.

## Conclusion

This task demonstrates the implementation and comparison of SVM and KNN classification algorithms. Feature scaling, hyperparameter tuning and cross-validation help build and evaluate reliable classification models.

## Author

Priyanka Jayakumar

AI/ML Intern — Cynaris Solutions
