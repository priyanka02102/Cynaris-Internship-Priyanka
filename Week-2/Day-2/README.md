# Week 2 – Day 2: Feature Scaling & Selection

## Objective

To understand and implement categorical encoding, feature scaling and feature selection using Python and Scikit-learn.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Jupyter Notebook
- Git and GitHub
- CIA Assistant

## Dataset

A sample employee promotion dataset containing 10 records and 8 original columns.

Target variable: Promotion

## Tasks Completed

### Categorical Encoding

- LabelEncoder
- OneHotEncoder
- OrdinalEncoder

### Feature Scaling

- StandardScaler
- MinMaxScaler
- RobustScaler
- Comparison of scaled values
- Histogram visualization
- Boxplot visualization

### Feature Selection

- Training and testing data separation
- Training-only fitting of preprocessing techniques
- SelectKBest using ANOVA F-test
- Top five feature selection
- Feature score visualization

## Results

| Feature       | ANOVA F-Score |
| ------------- | ------------: |
| Performance   |       25.0000 |
| Salary        |       15.7636 |
| Experience    |       12.7895 |
| TrainingHours |       11.6365 |
| Age           |        9.4150 |

Training dataset after feature selection: (8, 5)

Testing dataset after feature selection: (2, 5)

## Data Leakage Prevention

Encoders, scalers and the feature selector were fitted only on training data. Testing data was transformed using the fitted preprocessing objects.

## CIA Mentor Review

### Interaction 1

Reviewed categorical encoding and improved dataset integration and verification.

### Interaction 2

Reviewed feature scaling, feature selection and data leakage prevention.

Improvements:

- Added boxplot visualization.
- Handled unknown ordinal categories.
- Documented feature selection results and dataset limitations.

## Limitations

The dataset is small and intended for educational purposes. Feature scores are not reliable evidence for real-world employment decisions.

## Learning Outcomes

- Understood different categorical encoding techniques.
- Learned the differences between scaling techniques.
- Understood the effect of outliers.
- Implemented feature selection using SelectKBest.
- Learned how to prevent data leakage.
- Improved code through AI mentor feedback.

## Self-Review Checklist

- [x] Dataset created successfully
- [x] LabelEncoder implemented
- [x] OneHotEncoder implemented
- [x] OrdinalEncoder implemented
- [x] StandardScaler implemented
- [x] MinMaxScaler implemented
- [x] RobustScaler implemented
- [x] Before and after scaling visualized
- [x] SelectKBest implemented
- [x] Top five features documented
- [x] Data leakage prevented
- [x] Two CIA mentor interactions completed
- [x] CIA feedback implemented
- [x] All screenshots saved
- [x] Notebook executed without errors
- [x] Final Git commit completed
- [x] Branch pushed to GitHub
- [x] Pull request raised
