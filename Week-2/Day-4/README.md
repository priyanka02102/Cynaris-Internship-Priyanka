# W2D4: Train/Test Split and Cross-Validation

## Cynaris AI/ML Internship

**Name:** Priyanka  
**Week:** 2  
**Day:** 4

## 1. Project Overview

This project demonstrates train/test splitting, feature scaling, cross-validation, model selection and experiment tracking using the Breast Cancer Wisconsin dataset and Logistic Regression.

## 2. Objectives

- Understand train/test splitting.
- Compare different split ratios.
- Implement feature scaling techniques.
- Prevent data leakage.
- Implement K-Fold and Stratified K-Fold Cross-Validation.
- Compare model performance.
- Select the best scaling method.
- Evaluate the final model using held-out testing data.
- Track experiments using MLflow.

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- MLflow
- SQLite
- Jupyter Notebook
- Git and GitHub

## 4. Dataset Description

The Breast Cancer Wisconsin dataset was loaded from the Scikit-learn library.

| Description       | Value |
| ----------------- | ----: |
| Total samples     |   569 |
| Input features    |    30 |
| Target classes    |     2 |
| Malignant samples |   212 |
| Benign samples    |   357 |
| Missing values    |     0 |
| Training samples  |   455 |
| Testing samples   |   114 |

Target labels:

- 0: Malignant
- 1: Benign

## 5. Project Workflow

Dataset Loading → Data Understanding → EDA → Stratified Train/Test Split → Feature Scaling → Model Training → Cross-Validation → Model Selection → Final Evaluation → MLflow Tracking → Validation Testing

## 6. Train/Test Split

An 80:20 stratified train/test split was implemented using random_state=42.

Different split ratios were compared within the training dataset:

- 70:30
- 80:20
- 90:10

The final testing dataset was kept separate from model selection.

## 7. Feature Scaling

The following scaling techniques were implemented:

- StandardScaler: Standardizes features using mean and standard deviation.
- MinMaxScaler: Scales features to a specified range.
- RobustScaler: Scales features using median and interquartile range.

A baseline model without scaling was also implemented.

Scalers were fitted only on training data to prevent data leakage.

## 8. Cross-Validation Results

| Method            | Mean Accuracy | Standard Deviation |
| ----------------- | ------------: | -----------------: |
| K-Fold            |        97.14% |             0.0237 |
| Stratified K-Fold |        97.80% |             0.0098 |

Stratified K-Fold produced higher mean accuracy and lower variability in this experiment.

## 9. Scaling Method Comparison

All scaling methods were compared using the same five stratified cross-validation folds.

| Scaling Method  | Mean CV Accuracy | Standard Deviation |
| --------------- | ---------------: | -----------------: |
| StandardScaler  |           97.80% |             0.0098 |
| RobustScaler    |           97.36% |             0.0132 |
| MinMaxScaler    |           97.14% |             0.0112 |
| Without Scaling |           94.51% |             0.0155 |

StandardScaler was selected because it achieved the highest mean cross-validation accuracy.

## 10. Final Model Evaluation

| Metric                    | Result              |
| ------------------------- | ------------------- |
| Algorithm                 | Logistic Regression |
| Selected scaler           | StandardScaler      |
| Cross-validation accuracy | 97.80%              |
| Final test accuracy       | 98.25%              |
| Correct predictions       | 112                 |
| Incorrect predictions     | 2                   |

### Confusion Matrix

| Actual / Predicted | Malignant | Benign |
| ------------------ | --------: | -----: |
| Malignant          |        41 |      1 |
| Benign             |         1 |     71 |

The final model correctly classified 112 out of 114 testing samples.

## 11. MLflow Experiment Tracking

MLflow was implemented using a SQLite tracking backend.

Experiment name: W2D4_Train_Test_Cross_Validation

The following experiment runs were recorded:

- Without Scaling
- StandardScaler
- MinMaxScaler
- RobustScaler
- Final_Selected_Model

Model parameters, cross-validation metrics, final test accuracy and the selected model were logged.

The MLflow dashboard was used to visualize experiment results.

## 12. Technical Challenges and Solutions

### Data Leakage

Scikit-learn pipelines were implemented to ensure that scaling statistics were learned only from training folds.

### MLflow Filesystem Compatibility

SQLite was used instead of filesystem-based tracking.

### Windows Multiprocessing Error

The MLflow server was configured to run with a single worker.

### Tracking Backend Mismatch

The notebook and MLflow dashboard were configured to use the same SQLite database.

## 13. CIA Mentor Interactions

Two CIA Full Stack Mentor interactions were completed.

### Interaction 1

- Improved dynamic train/test split assertions.
- Implemented scikit-learn pipelines.
- Improved data leakage prevention.

### Interaction 2

- Improved cross-validation assertions.
- Added model selection validation.
- Verified feature and target alignment.
- Improved MLflow experiment validation.

## 14. Validation Testing

Validation checks were implemented for:

- Training and testing sample counts.
- Train/test index overlap.
- Cross-validation fold counts.
- Accuracy ranges.
- Prediction counts.
- Confusion matrix sample counts.
- Best model selection.
- MLflow experiment names and status.
- Final test accuracy logging.

## 15. How to Run

1. Activate the Python virtual environment.
2. Install the required Python libraries.
3. Open train_test_cross_validation.ipynb.
4. Execute the notebook cells sequentially.
5. Start the MLflow dashboard using the SQLite tracking database.

Required libraries:

`pip install pandas numpy matplotlib seaborn scikit-learn mlflow notebook`

## 16. Limitations and Future Improvements

- The experiment uses a single dataset.
- Split ratio comparison uses a fixed random seed.
- Model selection is based on accuracy.
- Additional classification metrics can be explored.
- Hyperparameter tuning can be implemented.
- Repeated cross-validation can be performed.
- External dataset validation can be explored.

## 17. Conclusion

The project successfully demonstrates train/test splitting, feature scaling, cross-validation, model selection and MLflow experiment tracking.

StandardScaler with Logistic Regression achieved a mean cross-validation accuracy of 97.80% and final test accuracy of 98.25%.

This project is intended for educational purposes and not for clinical diagnosis.
