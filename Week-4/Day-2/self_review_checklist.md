# Self-Review Checklist – Week 4 Day 2

**Name:** Priyanka J  
**Organisation:** Cynaris Solutions  
**Internship Track:** AI/ML  
**Topic:** Bias-Variance Tradeoff & Regularisation

## 1. Dataset Preparation

- [x] Loaded the Scikit-learn Diabetes dataset.
- [x] Examined dataset dimensions and features.
- [x] Checked missing values and duplicate records.
- [x] Examined descriptive statistics.
- [x] Separated input features and target variable.
- [x] Performed an 80:20 train-test split.
- [x] Used random_state=42 for reproducibility.

## 2. Bias-Variance Tradeoff

- [x] Implemented baseline Linear Regression.
- [x] Implemented polynomial degrees 1, 2, 3 and 4.
- [x] Compared training and testing RMSE.
- [x] Calculated RMSE gaps.
- [x] Identified overfitting in complex polynomial models.
- [x] Generated bias-variance tradeoff visualisations.
- [x] Implemented learning curve analysis.

## 3. Regularisation

- [x] Implemented Ridge Regression (L2).
- [x] Implemented Lasso Regression (L1).
- [x] Standardised polynomial features using StandardScaler.
- [x] Used Scikit-learn pipelines.
- [x] Compared regularised and unregularised models.
- [x] Analysed coefficient shrinkage.
- [x] Calculated zero and non-zero coefficients.
- [x] Demonstrated Lasso feature selection across polynomial terms.

## 4. Hyperparameter Tuning

- [x] Implemented GridSearchCV.
- [x] Implemented RandomizedSearchCV.
- [x] Defined polynomial degree and alpha search spaces.
- [x] Used five-fold cross-validation.
- [x] Used negative root mean squared error scoring.
- [x] Compared search combinations and training runs.
- [x] Selected the final model based on mean CV RMSE.

## 5. Advanced Cross-Validation

- [x] Implemented Repeated K-Fold Cross-Validation.
- [x] Used five folds and three repeats.
- [x] Calculated mean training and validation RMSE.
- [x] Calculated validation RMSE standard deviation.
- [x] Implemented Nested Cross-Validation for Ridge tuning.
- [x] Used three inner folds and five outer folds.
- [x] Evaluated cross-validation reproducibility.

## 6. Model Evaluation

- [x] Calculated RMSE.
- [x] Calculated MAE.
- [x] Calculated MSE.
- [x] Calculated R².
- [x] Generated actual versus predicted visualisation.
- [x] Generated residual analysis.
- [x] Evaluated model generalisation.
- [x] Documented evaluation limitations.

## 7. MLflow Experiment Tracking

- [x] Configured SQLite tracking backend.
- [x] Created the W4D2_Bias_Variance_Regularisation experiment.
- [x] Tracked five model runs.
- [x] Logged model hyperparameters.
- [x] Logged evaluation metrics.
- [x] Logged trained model artifacts.
- [x] Added experiment metadata and tags.
- [x] Identified the selected final model.
- [x] Accessed the MLflow dashboard.
- [x] Successfully loaded the saved model.
- [x] Verified original and loaded model predictions.
- [x] Verified selected saved model configuration parameters.

## 8. Validation Tests

| Test | Description                            | Status |
| ---- | -------------------------------------- | ------ |
| 1    | Training and testing data separation   | PASS   |
| 2    | Prediction count verification          | PASS   |
| 3    | Finite prediction verification         | PASS   |
| 4    | Evaluation metric validation           | PASS   |
| 5    | Model selection verification           | PASS   |
| 6    | Prediction consistency                 | PASS   |
| 7    | Pipeline integrity                     | PASS   |
| 8    | Evaluation metric sanity               | PASS   |
| 9    | MLflow hyperparameter verification     | PASS   |
| 10   | Cross-validation reproducibility       | PASS   |
| 11   | Saved model prediction verification    | PASS   |
| 12   | Saved model configuration verification | PASS   |

**Total reported tests passed: 12/12**

## 9. CIA Mentor Review

- [x] Completed first Full Stack Mentor interaction.
- [x] Reviewed initial implementation feedback.
- [x] Implemented Repeated K-Fold Cross-Validation.
- [x] Implemented Nested Cross-Validation.
- [x] Added coefficient shrinkage analysis.
- [x] Added MLflow metadata.
- [x] Added saved model verification.
- [x] Added additional validation tests.
- [x] Completed second Full Stack Mentor interaction.
- [x] Implemented learning curves based on further feedback.
- [x] Added saved model parameter verification.
- [x] Documented remaining limitations.

## 10. Final Results

| Evaluation                            | Result                    |
| ------------------------------------- | ------------------------- |
| Selected model                        | Tuned Ridge – Grid Search |
| Final test RMSE                       | 53.6263                   |
| Loaded model RMSE                     | 53.6263                   |
| Mean Nested CV RMSE                   | 55.4253                   |
| Nested CV standard deviation          | 2.3638                    |
| Lasso zero coefficients               | 209/285                   |
| Original and loaded predictions match | True                      |
| Validation tests passed               | 12/12                     |
| MLflow model runs                     | 5                         |
| CIA mentor interactions               | 2                         |

## 11. Code Quality and Documentation

- [x] Used meaningful variable names.
- [x] Added explanatory code comments.
- [x] Organised implementation into notebook cells.
- [x] Used reusable Scikit-learn pipelines.
- [x] Created README.md documentation.
- [x] Documented installation and execution instructions.
- [x] Documented model results.
- [x] Documented known limitations.
- [x] Configured .gitignore for generated MLflow files.

## 12. Known Limitations

- The dataset is relatively small and intended for educational regression analysis.
- The built-in Diabetes dataset uses pre-scaled features.
- The test set was inspected during earlier educational comparisons.
- Nested Cross-Validation evaluates Ridge tuning rather than the complete model selection procedure.
- Learning curves illustrate bias-variance behaviour but do not provide formal mathematical decomposition.
- SQLite tracking is intended for local experimentation.
- Explicit missing-value imputation is not included.
- Saved model configuration checks cover selected parameters rather than every artifact.
- Validation tests do not establish clinical or production readiness.

## 13. GitHub Submission Checklist

- [x] Save all notebook changes.
- [x] Restart the kernel and verify sequential notebook execution.
- [x] Verify important screenshot evidence.
- [x] Confirm the correct Git branch.
- [x] Review Git status.
- [x] Verify that generated MLflow files are excluded.
- [x] Create the first descriptive Git commit.
- [x] Create the second descriptive Git commit.
- [x] Push changes to GitHub.
- [x] Verify uploaded files on GitHub.
- [x] Copy the correct GitHub submission link.
- [x] Complete the Cynaris portal submission.

## 14. Self-Assessment

The implementation demonstrates my understanding of bias-variance tradeoff, overfitting, regularisation, hyperparameter tuning, cross-validation and MLflow experiment tracking.

I incorporated mentor feedback to improve model evaluation, reproducibility, coefficient analysis, model persistence and validation.

**Implementation status:** Completed.

**Validation status:** 12/12 tests reported as passed.

**Documentation status:** Completed.

**GitHub submission status:** Pending.
