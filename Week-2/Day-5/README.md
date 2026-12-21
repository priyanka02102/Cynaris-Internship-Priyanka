# Week 2 – Day 5: End-to-End Preprocessing Pipeline

## Intern Details

- Name: Priyanka
- Organization: Cynaris Solutions
- Domain: Artificial Intelligence and Machine Learning
- Week: 2
- Day: 5
- Dataset: Titanic Dataset

## 1. Project Overview

This project implements an end-to-end machine learning preprocessing pipeline using the Titanic dataset. The main objective is to convert raw passenger data into clean, structured and machine learning-ready features.

The project also includes model training, evaluation, experiment tracking and reusable pipeline development.

## 2. Objectives

- Understand and explore the Titanic dataset.
- Handle missing values.
- Perform feature engineering and feature selection.
- Encode categorical variables.
- Scale numerical features.
- Prevent data leakage.
- Handle class imbalance.
- Compare machine learning models using cross-validation.
- Track experiments using MLflow.
- Export processed datasets.
- Save reusable preprocessing and prediction pipelines.

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- MLflow
- Joblib
- Jupyter Notebook
- VS Code
- Git and GitHub

## 4. Dataset Description

The Titanic dataset contains passenger information and their survival status.

The target variable is `Survived`.

- 0 – Not Survived
- 1 – Survived

## 5. Feature Engineering

Two new features were created:

### FamilySize

FamilySize = SibSp + Parch + 1

This represents the total number of family members, including the passenger.

### IsAlone

- 1 – Passenger travelled alone.
- 0 – Passenger travelled with family members.

Unnecessary columns were removed before model training.

## 6. Preprocessing Pipeline

| Feature Type | Features              | Preprocessing                              |
| ------------ | --------------------- | ------------------------------------------ |
| Numerical    | Age, Fare, FamilySize | Median imputation and StandardScaler       |
| Categorical  | Pclass, Sex, Embarked | Most frequent imputation and OneHotEncoder |
| Binary       | IsAlone               | Passthrough                                |

ColumnTransformer was used to combine different preprocessing operations into a single pipeline.

## 7. Train-Test Split

The dataset was divided into:

- Training dataset: 80%
- Testing dataset: 20%
- Random state: 42
- Stratified sampling: Enabled

Preprocessing parameters were learned only from the training data to prevent data leakage.

## 8. Class Imbalance Handling

Two Logistic Regression configurations were compared:

- Baseline Logistic Regression
- Balanced Logistic Regression

Stratified cross-validation was used to evaluate both configurations.

The best model was selected based on the mean cross-validation F1-score.

## 9. Model Evaluation

The selected model was evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC score
- Confusion matrix
- ROC curve

The final evaluation metrics are available in `outputs/final_model_metrics.csv`.

## 10. MLflow Experiment Tracking

MLflow was used to track model parameters, evaluation metrics and model artifacts.

Experiment name:

`W2D5_Titanic_Preprocessing_Pipeline`

Experiment runs:

- Baseline_Logistic_Regression
- Balanced_Logistic_Regression
- Final_Selected_Model

A local SQLite database was used as the MLflow tracking backend.

## 11. Exported Datasets

The following files were generated:

- `outputs/titanic_train_processed.csv`
- `outputs/titanic_test_processed.csv`
- `outputs/feature_names.csv`
- `outputs/cv_model_comparison.csv`
- `outputs/final_model_metrics.csv`

## 12. Reusable Pipelines

Two reusable pipelines were developed:

### Preprocessing Pipeline

`models/titanic_preprocessing_pipeline.joblib`

Converts raw passenger information into processed numerical features.

### Prediction Pipeline

`models/titanic_prediction_pipeline.joblib`

Performs feature engineering, preprocessing and survival prediction.

The custom feature engineering function is maintained separately in `titanic_features.py`.

## 13. Project Structure

    Day-5/
    ├── data/
    │   └── titanic.csv
    ├── models/
    │   ├── titanic_preprocessing_pipeline.joblib
    │   └── titanic_prediction_pipeline.joblib
    ├── outputs/
    │   ├── titanic_train_processed.csv
    │   ├── titanic_test_processed.csv
    │   ├── feature_names.csv
    │   ├── cv_model_comparison.csv
    │   └── final_model_metrics.csv
    ├── screenshots/
    ├── titanic_features.py
    ├── titanic_preprocessing_pipeline.ipynb
    └── README.md

## 14. CIA Mentor Interactions

CIA Mentor was consulted during project development.

### Interaction 1

- Feature engineering review.
- Dataset validation.
- Data leakage prevention.
- Preprocessing recommendations.

### Interaction 2

The implementation was submitted in seven parts for review.

The mentor raised concerns regarding raw input consistency and the availability of the custom feature engineering module.

Additional validation tests were performed to address these concerns.

The mentor's final response was limited to Part 7 because the earlier parts were not retained in its available conversation context.

## 15. Validation and Testing

The following validation checks were performed:

- Dataset size verification.
- Missing value verification.
- Feature consistency.
- Train-test separation.
- Preprocessing output consistency.
- Saved pipeline availability.
- Model prediction consistency.
- Prediction probability validation.
- Missing input and unknown category handling.

## 16. How to Run

1. Open the Day-5 folder in VS Code.
2. Activate the Python virtual environment.
3. Install the required Python libraries.
4. Open `titanic_preprocessing_pipeline.ipynb`.
5. Select the appropriate Python kernel.
6. Run the notebook cells sequentially.
7. Check the generated outputs and saved pipelines.

## 17. Limitations

- Only Logistic Regression configurations were compared.
- Median imputation may not capture all relationships between passenger features.
- The model was evaluated using the Titanic dataset only.
- Model performance may vary on unseen datasets.
- A complete consolidated CIA review was unavailable.

## 18. Future Improvements

- Compare additional machine learning algorithms.
- Perform hyperparameter tuning.
- Explore additional feature engineering techniques.
- Evaluate the pipeline on other datasets.
- Develop a simple prediction interface.

## 19. Learning Outcomes

Through this project, I learned how to build an end-to-end preprocessing pipeline, prevent data leakage, handle class imbalance, evaluate machine learning models, track experiments using MLflow and save reusable pipelines using Joblib.

## 20. Conclusion

The Titanic preprocessing project demonstrates a structured machine learning workflow from raw data exploration to reusable prediction pipeline development.

The implementation supports reproducibility, consistent preprocessing and future model integration.
