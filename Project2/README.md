# Project 2: Data Classification Using AI

Welcome to **Project 2: Data Classification Using AI** of the DecodeLabs AI Engineering Internship. This project demonstrates a multi-dataset supervised machine learning classification pipeline. It implements an interactive console sandbox supporting the **Iris**, **Wine**, and **Titanic** datasets.

---

## Datasets Supported

1.  **Iris Flower Dataset**
    *   **Goal**: Classify Iris samples into 3 species (*setosa*, *versicolor*, *virginica*).
    *   **Features**: Sepal length/width, petal length/width.
    *   **Vibe**: Classic balanced dataset with easily separable linear/non-linear boundaries.

2.  **Wine Quality Dataset**
    *   **Goal**: Classify wine samples into 3 cultivar classes based on chemical analyses.
    *   **Features**: 13 features (Alcohol, Malic acid, Magnesium, Flavanoids, Color intensity, Proline, etc.).
    *   **Vibe**: Higher dimensionality, showing how a Decision Tree handles split decisions across many features.

3.  **Titanic Survival Dataset**
    *   **Goal**: Classify passenger survival status (0: Not Survived, 1: Survived).
    *   **Features**: Passenger class (`Pclass`), gender (`Sex`), age (`Age`), family size (`SibSp`, `Parch`), and tickets price (`Fare`).
    *   **Vibe**: Real-world challenge showing data cleaning (handling null ages/fares) and categorical mapping (Sex string to binary). Includes an automatic offline generator if github download is blocked.

---

## Model Pipeline & Workflow

1.  **Dataset Selection & Preparation**: User chooses the dataset. Raw data is loaded, parsed into a pandas DataFrame, null values are imputed, and class schemas are displayed.
2.  **Data Splitting**: Stratified 80/20 train/test split via scikit-learn.
3.  **Model Selection & Training**: Trains a Decision Tree Classifier (`max_depth=3`) to demonstrate hierarchical rules. Displays feature importances.
4.  **Testing & Evaluation**: Validates against the unseen 20% split and reports Accuracy, Precision, Recall, F1-Score, and a Confusion Matrix.
5.  **Verification & Summary**: Outputs a formatted QA check block to confirm verification status.

---

## Execution Instructions

### Run the Classifier Sandbox
Run the Python script directly:
```bash
cd c:\GitHub\decodelabs_tasks\Project2
python classify.py
```

Upon launching, the interactive menu will prompt you to make a choice:
```text
============================================================
         DecodeLabs AI Classifier Sandbox
============================================================
Select a dataset to train and evaluate:
  1. Iris Flower Dataset (Classifying iris species)
  2. Wine Dataset (Classifying wine types via chemical analysis)
  3. Titanic Survival Dataset (Predicting passenger survival)
  4. Run All Datasets (Sequential pipeline verification)
  5. Exit
------------------------------------------------------------
Enter choice (1-5): 
```
Choose `4` to run all pipelines sequentially and verify your model performance across all tasks!
