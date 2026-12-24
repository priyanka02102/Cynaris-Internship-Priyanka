# Week 3 - Day 1: Linear Regression - Scikit-Learn

**Name:** Priyanka J  
**Organization:** Cynaris Solutions  
**Topic:** Linear Regression, Ridge and Lasso Regression

## Objective

To understand regression algorithms and train, evaluate and compare Linear Regression, Ridge and Lasso models using a real-world dataset.

## Dataset

California Housing Dataset from Scikit-Learn.

- Total records: 20,640
- Input features: 8
- Target variable: Median house value
- Training data: 80%
- Testing data: 20%
- Random state: 42

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-Learn
- Jupyter Notebook
- Git and GitHub

## Implementation Steps

1. Imported the required libraries.
2. Loaded and explored the California Housing dataset.
3. Checked missing values and statistical information.
4. Separated input features and target variable.
5. Split the dataset into training and testing sets.
6. Applied StandardScaler to the input features.
7. Trained the Linear Regression model.
8. Displayed coefficients and intercept.
9. Evaluated the model using regression metrics.
10. Plotted actual vs predicted values and residuals.
11. Trained Ridge and Lasso Regression models.
12. Compared the performance of all three models.

## Models Used

### Linear Regression

Predicts continuous numerical values by minimizing the sum of squared errors.

### Ridge Regression

Uses L2 regularization to reduce large coefficient values.

Alpha: 1.0

### Lasso Regression

Uses L1 regularization to reduce coefficient values and can perform feature selection.

Alpha: 0.01

## Evaluation Metrics

- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- Mean Absolute Error (MAE)
- R² Score

The numerical results and model comparison table are available in the notebook.

## Data Leakage Prevention

StandardScaler was fitted only on the training data. The same fitted scaler was used to transform the testing data. All models were trained using training data and evaluated using held-out testing data.

## Visualizations

- Actual vs Predicted Plot
- Residual Plot
- R² Comparison Chart
- Coefficient Comparison Chart

## CIA Mentor Review

Two CIA interactions were completed using Full Stack Mentor Mode.

### Interaction 1

- Reviewed model implementation.
- Verified feature scaling and data leakage prevention.
- Reviewed evaluation metrics and visualizations.
- Suggested minor improvements.

### Interaction 2

- Reviewed the updated code.
- Verified the Lasso alpha explanation.
- Reviewed the improved comparison chart.
- Confirmed readiness for Git commit.

## Improvements Applied

- Added comments explaining the Lasso alpha parameter.
- Improved graph readability using label rotation.
- Used tight_layout() to prevent plot labels from being clipped.

## Limitations

- Hyperparameter tuning was not performed.
- Models were evaluated using a single train-test split.
- Linear models may not capture complex nonlinear relationships.

## Self-Review Checklist

- [x] Real-world dataset loaded
- [x] Dataset exploration completed
- [x] Train-test split implemented
- [x] Feature scaling applied
- [x] Data leakage prevention implemented
- [x] Linear Regression trained
- [x] Coefficients and intercept displayed
- [x] MSE, RMSE, MAE and R² calculated
- [x] Actual vs predicted plot created
- [x] Residual plot created
- [x] Ridge Regression trained
- [x] Lasso Regression trained
- [x] Model comparison table created
- [x] Two CIA interactions completed
- [x] Output evidence saved and verified
- [x] Notebook execution verified
- [x] Git commits completed
- [x] Pull Request raised

## Conclusion

This practical helped me understand Linear Regression and regularization techniques. I learned how to train regression models, evaluate prediction performance, prevent data leakage and compare Linear Regression, Ridge and Lasso models.
