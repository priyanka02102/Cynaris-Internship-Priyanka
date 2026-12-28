# Week 3 – Day 3: Decision Trees and Random Forests

## Objective

To understand and implement Decision Tree and Random Forest classification algorithms, compare their performance, identify overfitting and track machine learning experiments using MLflow.

## Dataset

The Iris dataset from Scikit-learn is used for this implementation.

- Original samples: 150
- Features: 4
- Target classes: 3
- Samples after duplicate removal: 149
- Training and testing split: 80:20

### Input Features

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
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- MLflow
- Skops
- Jupyter Notebook
- VS Code
- Git and GitHub

## Implementation

1. Dataset loading and understanding
2. Data cleaning and exploratory data analysis
3. Stratified train-test split
4. Decision Tree using Gini impurity
5. Decision Tree using Entropy
6. Decision Tree visualization
7. Feature importance analysis
8. Overfitting analysis
9. Hyperparameter tuning using maximum tree depth
10. Random Forest classification
11. Model performance comparison
12. Five-fold cross-validation
13. Model selection and testing
14. MLflow experiment tracking

## Models Implemented

| Model                   | Configuration                                 |
| ----------------------- | --------------------------------------------- |
| Decision Tree – Gini    | criterion="gini"                              |
| Decision Tree – Entropy | criterion="entropy"                           |
| Tuned Decision Tree     | Maximum depth selected using cross-validation |
| Random Forest           | n_estimators=100                              |

All models use random_state=42 for reproducibility.

## Evaluation Metrics

- Training accuracy
- Testing accuracy
- Precision
- Recall
- F1-score
- Confusion matrix
- Cross-validation mean accuracy
- Cross-validation standard deviation
- Training and testing accuracy gap

The detailed model comparison results and visualizations are available in the Jupyter Notebook.

## Hyperparameter Tuning

Different maximum depth values were evaluated using five-fold cross-validation on the training dataset.

The depth with the highest mean cross-validation accuracy was selected for the tuned Decision Tree.

## MLflow Experiment Tracking

Experiment Name: W3D3_Decision_Tree_Random_Forest

MLflow was used to record:

- Model parameters
- Evaluation metrics
- Cross-validation scores
- Trained model artifacts
- Model input signatures

The models were serialized using Skops with an explicitly specified trusted tree type for the locally trained models.

## Model Testing

The following validation checks were performed:

- Missing value validation
- Training and testing index overlap validation
- Prediction count validation
- Predicted class validation
- New sample prediction validation

## CIA Code Reviews

Two CIA interactions were completed using Full Stack Mentor Mode.

### Review 1

- Decision Tree implementation
- Gini and Entropy comparison
- Hyperparameter tuning
- Overfitting analysis
- Data leakage prevention

Improvement: Explicit accuracy scoring was added during hyperparameter tuning.

### Review 2

- Random Forest implementation
- Model evaluation
- Cross-validation
- Reproducibility
- Model serialization

Improvement: Library version documentation was added to the notebook.

## Evidence

- [CIA Review 1](screenshots/CIA_Review_1.png)
- [CIA Review 2](screenshots/CIA_Review_2.png)
- [MLflow Experiment Dashboard](screenshots/mlflow_experiment.png)

All other implementation outputs and visualizations are available in the notebook.

## How to Run

1. Activate the Python virtual environment.
2. Open decision_tree_random_forest.ipynb in VS Code.
3. Select the virtual environment as the notebook kernel.
4. Run all notebook cells in order.
5. Open the MLflow dashboard to view experiment results.

## Limitations and Future Improvements

- The Iris dataset is relatively small.
- Hyperparameter tuning was limited to Decision Tree depth.
- Random Forest hyperparameters were not tuned.
- Nested cross-validation can provide a more rigorous model comparison.
- Additional datasets can be used to evaluate generalization.

## Learning Outcomes

- Understood Gini impurity and information gain.
- Learned how Decision Trees perform classification.
- Understood overfitting and hyperparameter tuning.
- Learned ensemble learning using Random Forest.
- Compared models using multiple evaluation metrics.
- Implemented cross-validation and model testing.
- Tracked machine learning experiments using MLflow.

## Conclusion

Decision Tree and Random Forest classifiers were implemented and evaluated using the Iris dataset. Hyperparameter tuning and cross-validation were used to study model performance. MLflow was used to track experiments, parameters, metrics and trained models.

## Author

Priyanka Jayakumar

AI/ML Intern – Cynaris Solutions

Week 3 – Day 3
