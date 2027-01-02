# Week 4 Day 2 – Bias-Variance Tradeoff & Regularisation

## Intern Details

- **Name:** Priyanka J
- **Organisation:** Cynaris Solutions
- **Internship Track:** AI/ML
- **Week:** 4
- **Day:** 2
- **Topic:** Bias-Variance Tradeoff, Regularisation and Hyperparameter Tuning

## 1. Objective

The objective of this task is to understand the bias-variance tradeoff, identify overfitting, apply Ridge and Lasso regularisation, perform systematic hyperparameter tuning, evaluate model generalisation and track machine learning experiments using MLflow.

## 2. Dataset

The Scikit-learn Diabetes regression dataset was used for this implementation.

| Property         | Details          |
| ---------------- | ---------------- |
| Dataset          | Sklearn Diabetes |
| Total samples    | 442              |
| Input features   | 10               |
| Target variables | 1                |
| Training samples | 353              |
| Testing samples  | 89               |
| Train-test ratio | 80:20            |
| Random state     | 42               |
| Problem type     | Regression       |

## 3. Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- MLflow
- SQLite
- Jupyter Notebook
- Git and GitHub

## 4. Implementation Workflow

1. Load and understand the dataset.
2. Perform exploratory data analysis.
3. Split the dataset into training and testing sets.
4. Train a baseline Linear Regression model.
5. Analyse polynomial model complexity.
6. Apply Ridge and Lasso regularisation.
7. Compare training and validation errors.
8. Perform Grid Search and Randomized Search.
9. Evaluate models using cross-validation.
10. Select the final model using CV RMSE.
11. Evaluate final model predictions.
12. Track experiments and save models using MLflow.
13. Implement Repeated K-Fold Cross-Validation.
14. Implement Nested Cross-Validation.
15. Analyse coefficient shrinkage.
16. Add MLflow experiment metadata.
17. Verify saved model predictions.
18. Generate learning curves.
19. Perform model validation tests.
20. Verify saved model configuration.

## 5. Models Implemented

- Linear Regression
- Polynomial Regression
- Ridge Regression
- Lasso Regression
- Tuned Ridge using Grid Search
- Tuned Ridge using Randomized Search

The polynomial regression pipelines follow this preprocessing order:

Polynomial Features → StandardScaler → Regression Model

## 6. Bias-Variance Tradeoff Analysis

Repeated K-Fold Cross-Validation was performed using five folds and three repeats.

| Polynomial Degree | Mean Training RMSE | Mean Validation RMSE | Validation RMSE Std |  RMSE Gap |
| ----------------- | -----------------: | -------------------: | ------------------: | --------: |
| 1                 |            53.3538 |              55.2332 |              3.5286 |    1.8794 |
| 2                 |            47.6337 |              63.3508 |              5.6407 |   15.7171 |
| 3                 |            13.6382 |            1354.1651 |            558.2662 | 1340.5268 |
| 4                 |             0.0000 |             372.4886 |             86.5402 |  372.4886 |

Degree 1 achieved the lowest mean validation RMSE among the unregularised polynomial models.

Higher polynomial degrees demonstrated severe overfitting, with low training errors and substantially higher validation errors.

## 7. Regularisation and Coefficient Shrinkage

Ridge and Lasso regularisation were implemented to control excessive model complexity.

| Model                 | Total Coefficients | Mean Absolute Coefficient | Maximum Absolute Coefficient | Zero Coefficients |
| --------------------- | -----------------: | ------------------------: | ---------------------------: | ----------------: |
| Polynomial Regression |                285 |                11120.6620 |                  164964.2583 |                 0 |
| Ridge Regression      |                285 |                   10.9090 |                      39.6961 |                 0 |
| Lasso Regression      |                285 |                    0.8463 |                      22.7849 |               209 |

Ridge substantially reduced coefficient magnitudes while retaining all polynomial features.

Lasso produced 209 zero coefficients and retained 76 non-zero coefficients, demonstrating feature selection across polynomial terms.

## 8. Hyperparameter Tuning

### Grid Search

- Polynomial degrees: 1, 2 and 3
- Alpha values: 0.01, 0.1, 1, 10 and 100
- Hyperparameter combinations: 15
- Cross-validation folds: 5
- CV training runs: 75

### Randomized Search

- Hyperparameter combinations sampled: 8
- Cross-validation folds: 5
- Random state: 42
- CV training runs: 40

Both approaches used negative root mean squared error as the scoring metric.

Randomized Search reduced the number of CV training runs by approximately 46.67% compared with Grid Search, excluding final refits.

## 9. Nested Cross-Validation

Nested Cross-Validation was implemented to reduce selection bias when evaluating the Ridge hyperparameter tuning procedure.

- Inner folds: 3
- Outer folds: 5
- Random state: 42

| Outer Fold |    RMSE |
| ---------- | ------: |
| Fold 1     | 53.5022 |
| Fold 2     | 56.7472 |
| Fold 3     | 52.8410 |
| Fold 4     | 54.7008 |
| Fold 5     | 59.3355 |

- Mean Nested CV RMSE: 55.4253
- Standard deviation: 2.3638
- Previous Grid Search CV RMSE: 55.8645

The results provide an estimate of Ridge tuning performance across outer validation folds. The two CV scores are not directly comparable as evidence of performance improvement because their evaluation configurations differ.

## 10. Learning Curve Analysis

Learning curves were implemented for:

- Linear Regression
- Polynomial Regression with degree 3
- Tuned Ridge Regression

Five training subset sizes and five-fold cross-validation were used to examine how training and validation errors change with the amount of training data.

This analysis provides additional evidence for understanding model complexity and generalisation.

## 11. Final Model

The selected final model was Tuned Ridge Regression using Grid Search.

| Property                               | Result                    |
| -------------------------------------- | ------------------------- |
| Selected model                         | Tuned Ridge – Grid Search |
| Test RMSE                              | 53.6263                   |
| Loaded model RMSE                      | 53.6263                   |
| Original and loaded predictions match  | True                      |
| Saved model configuration verification | Passed                    |

The model was selected using mean cross-validation RMSE. The test RMSE is reported as an educational evaluation result rather than a completely independent blind-test estimate.

## 12. MLflow Experiment Tracking

MLflow was used to track model parameters, evaluation metrics, experiment metadata and trained model artifacts.

Experiment name: `W4D2_Bias_Variance_Regularisation`

Tracking URI: `sqlite:///mlflow.db`

Five model runs were successfully tracked.

### Tracked Metrics

- Training RMSE
- Testing RMSE
- Testing MAE
- Testing R²
- RMSE gap

### Experiment Tags

- Author
- Dataset
- Dataset library version
- Week
- Day
- Run type
- Random state
- Notebook version
- Selected model

The selected model was successfully loaded from MLflow and its predictions and selected configuration parameters were verified against the original model.

## 13. Validation Tests

| Test | Description                            | Status |
| ---- | -------------------------------------- | ------ |
| 1    | Training and testing data separation   | Passed |
| 2    | Prediction count verification          | Passed |
| 3    | Finite prediction verification         | Passed |
| 4    | Evaluation metric validation           | Passed |
| 5    | Model selection verification           | Passed |
| 6    | Prediction consistency                 | Passed |
| 7    | Pipeline integrity                     | Passed |
| 8    | Evaluation metric sanity               | Passed |
| 9    | MLflow hyperparameter verification     | Passed |
| 10   | Cross-validation reproducibility       | Passed |
| 11   | Saved model prediction verification    | Passed |
| 12   | Saved model configuration verification | Passed |

**Total validation tests reported as passed: 12/12.**

## 14. CIA Mentor Interactions

Two Full Stack Mentor interactions were completed.

The following improvements were implemented based on mentor feedback:

- Repeated K-Fold Cross-Validation
- Nested Cross-Validation
- Coefficient shrinkage analysis
- MLflow experiment tagging
- Saved model loading and verification
- Additional validation tests
- Learning curve analysis
- Saved model parameter verification

## 15. Project Structure

```text
Week-4/
└── Day-2/
    ├── bias_variance_regularization.ipynb
    ├── README.md
    ├── self_review_checklist.md
    ├── .gitignore
    └── screenshots/
```

MLflow databases and generated model artifacts are stored locally and excluded from Git tracking.

## 16. How to Run

### Install dependencies

```bash
pip install numpy pandas matplotlib seaborn scikit-learn mlflow jupyter
```

### Run the notebook

Open `bias_variance_regularization.ipynb` using Jupyter Notebook or Visual Studio Code.

Select the appropriate Python environment and execute the cells sequentially.

Run the notebook with Week-4/Day-2 as the working directory to keep MLflow storage paths consistent.

### Launch MLflow UI

From the Day-2 directory, execute:

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5000
```

Open the following address in# Week 4 Day 2 – Bias-Variance Tradeoff & Regularisation

## Intern Details

- **Name:** Priyanka J
- **Organisation:** Cynaris Solutions
- **Internship Track:** AI/ML
- **Week:** 4
- **Day:** 2
- **Topic:** Bias-Variance Tradeoff, Regularisation and Hyperparameter Tuning

## 1. Objective

The objective of this task is to understand the bias-variance tradeoff, identify overfitting, apply Ridge and Lasso regularisation, perform systematic hyperparameter tuning, evaluate model generalisation and track machine learning experiments using MLflow.

## 2. Dataset

The Scikit-learn Diabetes regression dataset was used for this implementation.

| Property         | Details          |
| ---------------- | ---------------- |
| Dataset          | Sklearn Diabetes |
| Total samples    | 442              |
| Input features   | 10               |
| Target variables | 1                |
| Training samples | 353              |
| Testing samples  | 89               |
| Train-test ratio | 80:20            |
| Random state     | 42               |
| Problem type     | Regression       |

## 3. Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- MLflow
- SQLite
- Jupyter Notebook
- Git and GitHub

## 4. Implementation Workflow

1. Load and understand the dataset.
2. Perform exploratory data analysis.
3. Split the dataset into training and testing sets.
4. Train a baseline Linear Regression model.
5. Analyse polynomial model complexity.
6. Apply Ridge and Lasso regularisation.
7. Compare training and validation errors.
8. Perform Grid Search and Randomized Search.
9. Evaluate models using cross-validation.
10. Select the final model using CV RMSE.
11. Evaluate final model predictions.
12. Track experiments and save models using MLflow.
13. Implement Repeated K-Fold Cross-Validation.
14. Implement Nested Cross-Validation.
15. Analyse coefficient shrinkage.
16. Add MLflow experiment metadata.
17. Verify saved model predictions.
18. Generate learning curves.
19. Perform model validation tests.
20. Verify saved model configuration.

## 5. Models Implemented

- Linear Regression
- Polynomial Regression
- Ridge Regression
- Lasso Regression
- Tuned Ridge using Grid Search
- Tuned Ridge using Randomized Search

The polynomial regression pipelines follow this preprocessing order:

Polynomial Features → StandardScaler → Regression Model

## 6. Bias-Variance Tradeoff Analysis

Repeated K-Fold Cross-Validation was performed using five folds and three repeats.

| Polynomial Degree | Mean Training RMSE | Mean Validation RMSE | Validation RMSE Std |  RMSE Gap |
| ----------------- | -----------------: | -------------------: | ------------------: | --------: |
| 1                 |            53.3538 |              55.2332 |              3.5286 |    1.8794 |
| 2                 |            47.6337 |              63.3508 |              5.6407 |   15.7171 |
| 3                 |            13.6382 |            1354.1651 |            558.2662 | 1340.5268 |
| 4                 |             0.0000 |             372.4886 |             86.5402 |  372.4886 |

Degree 1 achieved the lowest mean validation RMSE among the unregularised polynomial models.

Higher polynomial degrees demonstrated severe overfitting, with low training errors and substantially higher validation errors.

## 7. Regularisation and Coefficient Shrinkage

Ridge and Lasso regularisation were implemented to control excessive model complexity.

| Model                 | Total Coefficients | Mean Absolute Coefficient | Maximum Absolute Coefficient | Zero Coefficients |
| --------------------- | -----------------: | ------------------------: | ---------------------------: | ----------------: |
| Polynomial Regression |                285 |                11120.6620 |                  164964.2583 |                 0 |
| Ridge Regression      |                285 |                   10.9090 |                      39.6961 |                 0 |
| Lasso Regression      |                285 |                    0.8463 |                      22.7849 |               209 |

Ridge substantially reduced coefficient magnitudes while retaining all polynomial features.

Lasso produced 209 zero coefficients and retained 76 non-zero coefficients, demonstrating feature selection across polynomial terms.

## 8. Hyperparameter Tuning

### Grid Search

- Polynomial degrees: 1, 2 and 3
- Alpha values: 0.01, 0.1, 1, 10 and 100
- Hyperparameter combinations: 15
- Cross-validation folds: 5
- CV training runs: 75

### Randomized Search

- Hyperparameter combinations sampled: 8
- Cross-validation folds: 5
- Random state: 42
- CV training runs: 40

Both approaches used negative root mean squared error as the scoring metric.

Randomized Search reduced the number of CV training runs by approximately 46.67% compared with Grid Search, excluding final refits.

## 9. Nested Cross-Validation

Nested Cross-Validation was implemented to reduce selection bias when evaluating the Ridge hyperparameter tuning procedure.

- Inner folds: 3
- Outer folds: 5
- Random state: 42

| Outer Fold |    RMSE |
| ---------- | ------: |
| Fold 1     | 53.5022 |
| Fold 2     | 56.7472 |
| Fold 3     | 52.8410 |
| Fold 4     | 54.7008 |
| Fold 5     | 59.3355 |

- Mean Nested CV RMSE: 55.4253
- Standard deviation: 2.3638
- Previous Grid Search CV RMSE: 55.8645

The results provide an estimate of Ridge tuning performance across outer validation folds. The two CV scores are not directly comparable as evidence of performance improvement because their evaluation configurations differ.

## 10. Learning Curve Analysis

Learning curves were implemented for:

- Linear Regression
- Polynomial Regression with degree 3
- Tuned Ridge Regression

Five training subset sizes and five-fold cross-validation were used to examine how training and validation errors change with the amount of training data.

This analysis provides additional evidence for understanding model complexity and generalisation.

## 11. Final Model

The selected final model was Tuned Ridge Regression using Grid Search.

| Property                               | Result                    |
| -------------------------------------- | ------------------------- |
| Selected model                         | Tuned Ridge – Grid Search |
| Test RMSE                              | 53.6263                   |
| Loaded model RMSE                      | 53.6263                   |
| Original and loaded predictions match  | True                      |
| Saved model configuration verification | Passed                    |

The model was selected using mean cross-validation RMSE. The test RMSE is reported as an educational evaluation result rather than a completely independent blind-test estimate.

## 12. MLflow Experiment Tracking

MLflow was used to track model parameters, evaluation metrics, experiment metadata and trained model artifacts.

Experiment name: `W4D2_Bias_Variance_Regularisation`

Tracking URI: `sqlite:///mlflow.db`

Five model runs were successfully tracked.

### Tracked Metrics

- Training RMSE
- Testing RMSE
- Testing MAE
- Testing R²
- RMSE gap

### Experiment Tags

- Author
- Dataset
- Dataset library version
- Week
- Day
- Run type
- Random state
- Notebook version
- Selected model

The selected model was successfully loaded from MLflow and its predictions and selected configuration parameters were verified against the original model.

## 13. Validation Tests

| Test | Description                            | Status |
| ---- | -------------------------------------- | ------ |
| 1    | Training and testing data separation   | Passed |
| 2    | Prediction count verification          | Passed |
| 3    | Finite prediction verification         | Passed |
| 4    | Evaluation metric validation           | Passed |
| 5    | Model selection verification           | Passed |
| 6    | Prediction consistency                 | Passed |
| 7    | Pipeline integrity                     | Passed |
| 8    | Evaluation metric sanity               | Passed |
| 9    | MLflow hyperparameter verification     | Passed |
| 10   | Cross-validation reproducibility       | Passed |
| 11   | Saved model prediction verification    | Passed |
| 12   | Saved model configuration verification | Passed |

**Total validation tests reported as passed: 12/12.**

## 14. CIA Mentor Interactions

Two Full Stack Mentor interactions were completed.

The following improvements were implemented based on mentor feedback:

- Repeated K-Fold Cross-Validation
- Nested Cross-Validation
- Coefficient shrinkage analysis
- MLflow experiment tagging
- Saved model loading and verification
- Additional validation tests
- Learning curve analysis
- Saved model parameter verification

## 15. Project Structure

```text
Week-4/
└── Day-2/
    ├── bias_variance_regularization.ipynb
    ├── README.md
    ├── self_review_checklist.md
    ├── .gitignore
    └── screenshots/
```

MLflow databases and generated model artifacts are stored locally and excluded from Git tracking.

## 16. How to Run

### Install dependencies

```bash
pip install numpy pandas matplotlib seaborn scikit-learn mlflow jupyter
```

### Run the notebook

Open `bias_variance_regularization.ipynb` using Jupyter Notebook or Visual Studio Code.

Select the appropriate Python environment and execute the cells sequentially.

Run the notebook with Week-4/Day-2 as the working directory to keep MLflow storage paths consistent.

### Launch MLflow UI

From the Day-2 directory, execute:

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5000
```

Open the following address in
