import os
import pickle
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

def main():
    print("--- Phase 2: Data Preprocessing and Model Training ---")
    
    # 1. Load Dataset
    dataset_path = os.path.join("dataset", "health_dataset.csv")
    if not os.path.exists(dataset_path):
        print(f"Error: Dataset not found at {dataset_path}!")
        return
        
    df = pd.read_csv(dataset_path)
    print(f"Dataset loaded successfully. Shape: {df.shape}")
    
    # 2. Basic Cleaning
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)
    print(f"Dataset shape after removing duplicates/missing values: {df.shape}")
    
    # 3. Categorical Encodings and Preprocessing Mappings
    # Binary variables mapping
    binary_cols = ['smoking', 'alcohol', 'married']
    for col in binary_cols:
        df[col] = df[col].astype(str).str.lower().map({'yes': 1, 'no': 0})
        
    # Ordinal variables mapping
    exercise_map = {'none': 0, 'low': 1, 'medium': 2, 'high': 3}
    df['exercise'] = df['exercise'].astype(str).str.lower().map(exercise_map)
    
    sugar_map = {'low': 0, 'medium': 1, 'high': 2}
    df['sugar_intake'] = df['sugar_intake'].astype(str).str.lower().map(sugar_map)
    
    # Nominal variables encoding (Profession)
    profession_le = LabelEncoder()
    df['profession'] = profession_le.fit_transform(df['profession'].astype(str))
    
    # Target variable mapping
    target_map = {'low': 0, 'high': 1}
    df['health_risk'] = df['health_risk'].astype(str).str.lower().map(target_map)
    
    # Ensure there are no NaNs after mapping
    df.dropna(inplace=True)
    print(f"Dataset shape after encoding and cleaning NaNs: {df.shape}")
    
    # 4. Feature Selection
    features = ['age', 'weight', 'height', 'exercise', 'sleep', 'sugar_intake', 'smoking', 'alcohol', 'married', 'profession', 'bmi']
    X = df[features]
    y = df['health_risk']
    
    # 5. Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    print(f"Train size: {X_train.shape[0]}, Test size: {X_test.shape[0]}")
    
    # 6. Feature Scaling (fit scaler on numerical features)
    num_cols = ['age', 'weight', 'height', 'sleep', 'bmi']
    scaler = StandardScaler()
    
    # We want a scaler that can scale all features or just numericals.
    # To keep inference simple, let's scale the numerical columns inside X_train and X_test.
    # But since scikit-learn models work best if the scale is consistent across all features or only numericals,
    # let's fit the scaler on numerical columns and transform them.
    X_train_scaled = X_train.copy()
    X_test_scaled = X_test.copy()
    
    X_train_scaled[num_cols] = scaler.fit_transform(X_train[num_cols])
    X_test_scaled[num_cols] = scaler.transform(X_test[num_cols])
    
    # 7. Model Training and Comparison
    models = {
        "Logistic Regression": LogisticRegression(random_state=42, max_iter=1000),
        "Decision Tree": DecisionTreeClassifier(random_state=42, max_depth=6),
        "Random Forest Classifier": RandomForestClassifier(random_state=42, n_estimators=100, max_depth=10),
        "XGBoost Classifier": XGBClassifier(random_state=42, use_label_encoder=False, eval_metric='logloss')
    }
    
    results = {}
    
    print("\n--- Model Comparison ---")
    for name, model in models.items():
        model.fit(X_train_scaled, y_train)
        preds = model.predict(X_test_scaled)
        
        acc = accuracy_score(y_test, preds)
        prec = precision_score(y_test, preds)
        rec = recall_score(y_test, preds)
        f1 = f1_score(y_test, preds)
        
        results[name] = {
            "model_obj": model,
            "accuracy": acc,
            "precision": prec,
            "recall": rec,
            "f1": f1
        }
        
        print(f"{name}:")
        print(f"  Accuracy:  {acc:.4f}")
        print(f"  Precision: {prec:.4f}")
        print(f"  Recall:    {rec:.4f}")
        print(f"  F1-Score:  {f1:.4f}")
        print("-" * 30)
        
    # 8. Save the Final Production Model (Random Forest) and Preprocessor Tools
    winning_model_name = "Random Forest Classifier"
    final_model = results[winning_model_name]["model_obj"]
    
    os.makedirs("model", exist_ok=True)
    
    model_output_path = os.path.join("model", "health_model.pkl")
    with open(model_output_path, "wb") as f:
        pickle.dump(final_model, f)
        
    preprocessor_output_path = os.path.join("model", "preprocessor.pkl")
    preprocessor_data = {
        "scaler": scaler,
        "profession_encoder": profession_le,
        "exercise_map": exercise_map,
        "sugar_map": sugar_map,
        "features": features,
        "num_cols": num_cols,
        "profession_list": list(profession_le.classes_)
    }
    with open(preprocessor_output_path, "wb") as f:
        pickle.dump(preprocessor_data, f)
        
    print(f"\nSuccessfully trained all models!")
    print(f"Saved Production Model: {model_output_path} (RF Accuracy: {results[winning_model_name]['accuracy']:.4f})")
    print(f"Saved Preprocessors: {preprocessor_output_path}")
    print("--- Done ---\n")

if __name__ == "__main__":
    main()
