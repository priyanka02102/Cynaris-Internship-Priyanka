# Week 3 – Day 5: Hyperparameter Tuning

## 1. Project Overview

This project demonstrates hyperparameter tuning using GridSearchCV and RandomizedSearchCV for Support Vector Machine (SVM) and K-Nearest Neighbors (KNN) classification models.

The objective is to compare baseline and tuned models, evaluate classification performance, analyse computational efficiency, and track experiments using MLflow.

## 2. Learning Objectives

- Understand hyperparameters and their impact on model performance.
- Implement GridSearchCV and RandomizedSearchCV.
- Compare baseline and tuned classification models.
- Apply stratified cross-validation.
- Prevent data leakage using Scikit-learn pipelines.
- Evaluate models using classification metrics.
- Track experiments using MLflow.
- Save, reload and test trained machine learning models.

## 3. Dataset

Breast Cancer Wisconsin Diagnostic Dataset, available through Scikit-learn.

| Attribute         | Description |
| ----------------- | ----------- |
| Total samples     | 569         |
| Input features    | 30          |
| Target classes    | 2           |
| Malignant samples | 212         |
| Benign samples    | 357         |
| Missing values    | 0           |
| Training samples  | 455         |
| Testing samples   | 114         |
| Train-test ratio  | 80:20       |
| Random state      | 42          |

Target labels:

- 0 – Malignant
- 1 – Benign

This dataset is used for educational machine learning experimentation, not clinical diagnosis.

## 4. Technologies Used

- Python
- Jupyter Notebook
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- MLflow
- SQLite
- Joblib
- Git and GitHub
- Visual Studio Code

## 5. Project Workflow

Dataset Loading → Exploratory Data Analysis → Stratified Train-Test Split → StandardScaler Pipeline → Baseline Model Training → Cross-Validation → Hyperparameter Tuning → Model Comparison → Best Model Selection → Test Evaluation → MLflow Tracking → Model Persistence → Model Testing

## 6. Machine Learning Models

### Support Vector Machine (SVM)

SVM is a supervised machine learning algorithm that identifies a decision boundary to separate different classes.

Hyperparameters tuned:

- C: 0.1, 1, 10, 100
- Kernel: linear, rbf
- Gamma: scale, auto

Total parameter combinations: 16.

### K-Nearest Neighbors (KNN)

KNN classifies a sample based on the classes of its nearest neighbouring samples.

Hyperparameters tuned:

- Number of neighbors: 3, 5, 7, 9, 11
- Weights: uniform, distance
- Distance parameter: 1, 2

Total parameter combinations: 20.

## 7. Data Preprocessing

- Checked dataset dimensions and missing values.
- Analysed target class distribution.
- Applied stratified train-test splitting.
- Used StandardScaler inside Scikit-learn pipelines.
- Prevented preprocessing-related data leakage during cross-validation.

## 8. Cross-Validation Strategy

Five-fold StratifiedKFold cross-validation was used with shuffling and random_state=42.

Evaluation metrics:

- Accuracy
- Macro Precision
- Macro Recall
- Macro F1-score

Macro F1-score was used as the primary model selection metric because it gives equal importance to both target classes.

## 9. Hyperparameter Tuning

### GridSearchCV

GridSearchCV evaluates every parameter combination in the specified search space.

### RandomizedSearchCV

RandomizedSearchCV evaluates a selected number of randomly sampled parameter combinations.

Ten iterations were used for each model with random_state=42.

## 10. Computational Workload Comparison

| Model | Grid combinations | Random combinations | Grid CV fits | Random CV fits |
| ----- | ----------------: | ------------------: | -----------: | -------------: |
| SVM   |                16 |                  10 |           80 |             50 |
| KNN   |                20 |                  10 |          100 |             50 |
| Total |                36 |                  20 |          180 |            100 |

RandomizedSearchCV reduced the number of cross-validation fits by 44.44%.

These calculations exclude final estimator refits.

## 11. Execution Time Comparison

| Model | GridSearchCV | RandomizedSearchCV |
| ----- | -----------: | -----------------: |
| SVM   |   7.6477 sec |         0.3981 sec |
| KNN   |   1.1283 sec |         0.3682 sec |
| Total |   8.7760 sec |         0.7663 sec |

The observed total execution time reduction was approximately 91.27%.

Execution times may vary depending on hardware, system resources and parallel processing overhead.

## 12. Model Comparison

Six model configurations were evaluated:

1. Baseline SVM
2. Baseline KNN
3. SVM with GridSearchCV
4. KNN with GridSearchCV
5. SVM with RandomizedSearchCV
6. KNN with RandomizedSearchCV

The best model was selected based on the highest mean cross-validation macro F1-score.

The selected model was subsequently evaluated using the independent test dataset.

Actual model performance metrics are available in the notebook outputs.

## 13. Performance Visualizations

The notebook includes:

- Target class distribution
- Model performance comparison
- Confusion matrix
- GridSearchCV and RandomizedSearchCV F1-score comparison
- Execution time comparison
- Parameter combination comparison
- Model improvement comparison
- Final test metrics
- Cross-validation versus test F1-score comparison

## 14. MLflow Experiment Tracking

Experiment name: W3D5_Hyperparameter_Tuning

Tracking backend: SQLite

The following information is recorded:

- Model name
- Search method
- Hyperparameters
- Cross-validation folds
- Cross-validation metrics
- Execution time for tuned models
- Final test metrics
- Selected model artifact

Six model configurations and one final selected model run are recorded per complete tracking execution.

## 15. Model Persistence

The selected trained pipeline is saved using Joblib.

Model path: models/best_model.pkl

The complete pipeline is saved so that preprocessing and classification can be reused together.

The model is also logged as an MLflow model artifact.

Only load model files from trusted sources.

## 16. Model Testing

The following validation checks are implemented:

| Test                      | Purpose                                                    |
| ------------------------- | ---------------------------------------------------------- |
| Model file existence      | Verify successful model saving                             |
| Prediction count          | Verify the number of predictions                           |
| Prediction labels         | Verify valid target labels                                 |
| Prediction consistency    | Compare original and reloaded model predictions            |
| Accuracy consistency      | Verify consistent evaluation results                       |
| MLflow model verification | Compare MLflow model predictions with original predictions |

Single-sample inference is also implemented to demonstrate model reuse.

## 17. CIA Mentor Review

Two CIA Full Stack Mentor Mode interactions were conducted.

### Interaction 1

- Reviewed preprocessing and data leakage prevention.
- Reviewed baseline model training.
- Reviewed hyperparameter search spaces.
- Identified redundant gamma combinations for the linear SVM kernel.
- Suggested reproducibility and dependency documentation improvements.

### Interaction 2

- Reviewed RandomizedSearchCV implementation.
- Confirmed the computational workload calculation.
- Reviewed independent test evaluation.
- Reviewed MLflow experiment tracking.
- Reviewed model persistence and testing code.
- Checked execution time logging for all four tuned models.

CIA interaction evidence is maintained in the CIA_Interactions folder.

## 18. How to Run

### Step 1: Create a virtual environment

```powershell
python -m venv venv
```

### Step 2: Activate the environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 4: Run the notebook

Open hyperparameter_tuning.ipynb in VS Code or Jupyter Notebook.

Select the virtual environment as the Python kernel and execute the cells sequentially.

### Step 5: Open MLflow dashboard

Run the following command from the Day-5 directory after executing the MLflow notebook cells:

```powershell
mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5000
```

Open http://localhost:5000 in a web browser.

## 19. Project Structure

```text
Day-5/
├── hyperparameter_tuning.ipynb
├── README.md
├── requirements.txt
├── models/
│   └── best_model.pkl
├── screenshots/
└── CIA_Interactions/
```

The MLflow database and artifact directories are generated locally during execution.

## 20. Limitations and Future Improvements

- Gamma is irrelevant for the linear SVM kernel, resulting in redundant parameter combinations.
- A conditional parameter grid could reduce unnecessary cross-validation fits.
- The dataset is relatively small.
- RandomizedSearchCV may not explore every possible parameter combination.
- Execution time measurements depend on the execution environment.
- Repeated experiments and nested cross-validation could provide more reliable performance comparisons.
- Bayesian optimization could be explored as an alternative tuning technique.

## 21. Conclusion

This project demonstrates the implementation and comparison of GridSearchCV and RandomizedSearchCV for SVM and KNN classification models.

RandomizedSearchCV reduced the computational workload from 180 to 100 cross-validation fits, achieving a 44.44% reduction.

MLflow was used for experiment tracking, while Joblib and assertion-based tests were used for model persistence and verification.

The project provides practical experience in hyperparameter optimization, model evaluation, reproducibility and machine learning experiment management.

## Author

Priyanka Jayakumar

AI/ML Intern – Cynaris Solutions

Week 3 – Day 5: Hyperparameter Tuning
