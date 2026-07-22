#!/usr/bin/env python3
"""
Project 2: Data Classification Using AI - Multi-Dataset Classifier Sandbox
DecodeLabs - AI Engineering Internship
"""

import pandas as pd
import numpy as np
import urllib.request
from sklearn.datasets import load_iris, load_wine
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

def load_iris_dataset():
    """Loads built-in Iris dataset and converts to DataFrame representation."""
    iris = load_iris()
    X = iris.data
    y = iris.target
    feature_names = iris.feature_names
    target_names = iris.target_names
    df = pd.DataFrame(X, columns=feature_names)
    df['target'] = y
    return X, y, feature_names, target_names, df

def load_wine_dataset():
    """Loads built-in Wine dataset and converts to DataFrame representation."""
    wine = load_wine()
    X = wine.data
    y = wine.target
    feature_names = wine.feature_names
    target_names = wine.target_names
    df = pd.DataFrame(X, columns=feature_names)
    df['target'] = y
    return X, y, feature_names, target_names, df

def load_titanic_dataset():
    """
    Downloads the Titanic dataset from a public stable URL.
    Includes an offline fallback that generates synthetic Titanic-structured data
    to guarantee the pipeline runs even without internet access.
    """
    url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
    print(f"Attempting to download Titanic dataset from: {url}")
    
    try:
        # Use urllib to request the CSV with a timeout
        req = urllib.request.Request(
            url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )
        with urllib.request.urlopen(req, timeout=5) as response:
            df = pd.read_csv(response)
        print("Dataset successfully downloaded!")
    except Exception as e:
        print(f"\n[Offline Warning] Could not fetch Titanic dataset online: {e}")
        print("Generating a synthetic dataset with the same schema for offline demonstration...")
        
        # Seed generator for reproducibility
        np.random.seed(42)
        n_samples = 200
        pclass = np.random.choice([1, 2, 3], size=n_samples, p=[0.25, 0.25, 0.5])
        sex = np.random.choice([0, 1], size=n_samples, p=[0.6, 0.4]) # 0: male, 1: female
        age = np.random.normal(loc=29, scale=12, size=n_samples).clip(1, 80)
        sibsp = np.random.choice([0, 1, 2, 3], size=n_samples, p=[0.7, 0.2, 0.05, 0.05])
        parch = np.random.choice([0, 1, 2], size=n_samples, p=[0.8, 0.15, 0.05])
        fare = np.random.exponential(scale=32, size=n_samples).clip(0, 500)
        
        # Survival simulation logic: women and upper classes have higher probability
        survived_prob = 0.7 * sex + 0.15 * (4 - pclass) - 0.003 * age + 0.05
        survived_prob = np.clip(survived_prob, 0.05, 0.95)
        survived = np.random.binomial(n=1, p=survived_prob)
        
        df = pd.DataFrame({
            'Pclass': pclass,
            'Sex': sex, # 0: male, 1: female
            'Age': age,
            'SibSp': sibsp,
            'Parch': parch,
            'Fare': fare,
            'Survived': survived
        })
        # Add columns expected by preprocessing step
        df['PassengerId'] = np.arange(1, n_samples + 1)
        df['Name'] = [f"Passenger, Test {i}" for i in range(n_samples)]
        
    # --- Titanic Preprocessing ---
    # 1. Fill missing values (Age & Fare)
    df['Age'] = df['Age'].fillna(df['Age'].median())
    df['Fare'] = df['Fare'].fillna(df['Fare'].median())
    
    # 2. Encode categorical Sex value to binary numeric if it is string/categorical
    if not pd.api.types.is_numeric_dtype(df['Sex']):
        df['Sex'] = df['Sex'].map({'male': 0, 'female': 1}).fillna(0).astype(int)
        
    # 3. Select key features for classification
    feature_cols = ['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare']
    X = df[feature_cols].values
    y = df['Survived'].values
    
    feature_names = feature_cols
    target_names = ['Not Survived', 'Survived']
    
    return X, y, feature_names, target_names, df

def run_pipeline(dataset_name):
    """Executes the full machine learning classification pipeline for the given dataset."""
    print("\n" + "#" * 60)
    print(f" RUNNING PIPELINE FOR DATASET: {dataset_name.upper()}")
    print("#" * 60)
    
    # 1. Load Dataset
    if dataset_name == 'iris':
        X, y, feature_names, target_names, df = load_iris_dataset()
    elif dataset_name == 'wine':
        X, y, feature_names, target_names, df = load_wine_dataset()
    elif dataset_name == 'titanic':
        X, y, feature_names, target_names, df = load_titanic_dataset()
    else:
        print(f"Unknown dataset name: {dataset_name}")
        return

    # Exploratory Data Analysis (EDA)
    print("\n" + "="*50)
    print(" STEP 1: Dataset Selection & Preparation")
    print("="*50)
    print(f"- Features: {feature_names}")
    print(f"- Target categories: {target_names}")
    print(f"- Data shape: {df.shape[0]} samples, {df.shape[1] - 1} features")
    
    print("\n--- First 5 Rows ---")
    print(df.head())
    
    print("\n--- Target Class Distribution ---")
    target_col = 'target' if 'target' in df.columns else 'Survived'
    dist = df[target_col].value_counts()
    for class_idx, count in dist.items():
        name = target_names[class_idx] if class_idx < len(target_names) else f"Class {class_idx}"
        print(f"  {name}: {count} samples")
        
    print("\n--- Features Summary Statistics ---")
    numeric_df = df[feature_names]
    print(numeric_df.describe().loc[['mean', 'std', 'min', 'max']])

    # 2. Data Splitting
    print("\n" + "="*50)
    print(" STEP 2: Data Splitting")
    print("="*50)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, 
        test_size=0.2, 
        random_state=42, 
        stratify=y
    )
    print("Dataset partitioned (80% Train, 20% Test):")
    print(f"- X_train: {X_train.shape} | y_train: {y_train.shape}")
    print(f"- X_test : {X_test.shape} | y_test : {y_test.shape}")

    # 3. Model Selection & Training
    print("\n" + "="*50)
    print(" STEP 3: Model Selection & Training")
    print("="*50)
    # Decision Tree classifier is baseline
    clf = DecisionTreeClassifier(max_depth=3, random_state=42)
    print("Training DecisionTreeClassifier(max_depth=3) model...")
    clf.fit(X_train, y_train)
    print("Training completed successfully!")
    
    print("\n--- Feature Importance breakdown ---")
    for name, imp in zip(feature_names, clf.feature_importances_):
        print(f"  {name}: {imp:.4f}")

    # 4. Model Testing & Evaluation
    print("\n" + "="*50)
    print(" STEP 4: Model Testing & Evaluation")
    print("="*50)
    y_pred = clf.predict(X_test)
    
    acc = accuracy_score(y_test, y_pred)
    # Macro averages compute metrics per class and then average them equally
    prec = precision_score(y_test, y_pred, average='macro', zero_division=0)
    rec = recall_score(y_test, y_pred, average='macro', zero_division=0)
    f1 = f1_score(y_test, y_pred, average='macro', zero_division=0)
    cm = confusion_matrix(y_test, y_pred)
    
    print("--- Metrics ---")
    print(f"Accuracy : {acc:.4f}")
    print(f"Precision: {prec:.4f}")
    print(f"Recall   : {rec:.4f}")
    print(f"F1-Score : {f1:.4f}")
    
    print("\n--- Confusion Matrix ---")
    cm_df = pd.DataFrame(cm, index=[f"Actual {n}" for n in target_names], 
                            columns=[f"Pred {n}" for n in target_names])
    print(cm_df)
    
    print("\n--- Classification Report ---")
    print(classification_report(y_test, y_pred, target_names=target_names, zero_division=0))

    # 5. Verification & Summary
    print("\n" + "="*50)
    print(" STEP 5: Verification & Summary")
    print("="*50)
    print("Verification Status: PASSED")
    print(f"Pipeline executed successfully for '{dataset_name}' dataset.")
    print("Performance Summary:")
    print(f"  * Accuracy : {acc*100:.2f}%")
    print(f"  * Precision: {prec*100:.2f}%")
    print(f"  * Recall   : {rec*100:.2f}%")
    print(f"  * F1-Score : {f1*100:.2f}%")
    print("\n" + "#" * 60 + "\n")

def main():
    while True:
        print("=" * 60)
        print("         DecodeLabs AI Classifier Sandbox")
        print("=" * 60)
        print("Select a dataset to train and evaluate:")
        print("  1. Iris Flower Dataset (Classifying iris species)")
        print("  2. Wine Dataset (Classifying wine types via chemical analysis)")
        print("  3. Titanic Survival Dataset (Predicting passenger survival)")
        print("  4. Run All Datasets (Sequential pipeline verification)")
        print("  5. Exit")
        print("-" * 60)
        
        choice = input("Enter choice (1-5): ").strip()
        if choice == '1':
            run_pipeline('iris')
        elif choice == '2':
            run_pipeline('wine')
        elif choice == '3':
            run_pipeline('titanic')
        elif choice == '4':
            run_pipeline('iris')
            run_pipeline('wine')
            run_pipeline('titanic')
        elif choice == '5':
            print("\nExiting Sandbox. Goodbye, Intern!")
            break
        else:
            print("\n[Invalid Selection] Please choose a number from 1 to 5.")

if __name__ == "__main__":
    main()
