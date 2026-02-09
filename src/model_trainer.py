import logging
import joblib
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, f1_score, accuracy_score

def train_and_evaluate(X_train, X_test, y_train, y_test):
    """
    Trains 4 models, evaluates them, and saves reports/models to the root directory.
    """
    models = {
        "RandomForest": RandomForestClassifier(n_estimators=100, max_depth=12, random_state=42),
        "XGBoost": XGBClassifier(n_estimators=100, learning_rate=0.1, max_depth=6, use_label_encoder=False, eval_metric='logloss', random_state=42),
        "LightGBM": LGBMClassifier(n_estimators=100, learning_rate=0.1, num_leaves=31, max_depth=6, random_state=42, verbose=-1),
        "LogisticRegression": Pipeline([
            ('scaler', StandardScaler()), 
            ('lr', LogisticRegression(max_iter=1000, random_state=42))
        ])
    }
    
    results = []
    
    # Ensure directories exist at the project root
    for folder in ['models', 'results']:
        if not os.path.exists(folder):
            os.makedirs(folder)

    report_path = os.path.join('results', 'model_performance_report.txt')

    with open(report_path, 'w') as f:
        for name, model in models.items():
            logging.info(f"Training {name}...")
            model.fit(X_train, y_train)
            
            # 1. Evaluation
            y_pred = model.predict(X_test)
            f1 = f1_score(y_test, y_pred)
            acc = accuracy_score(y_test, y_pred)
            report = classification_report(y_test, y_pred)
            
            logging.info(f"{name} Results - Accuracy: {acc:.4f}, F1-Score: {f1:.4f}")
            
            # 2. Extract Feature Importance (Critical for identifying 'key features')
            try:
                if hasattr(model, 'feature_importances_'):
                    importances = pd.Series(model.feature_importances_, index=X_test.columns)
                elif name == "LogisticRegression":
                    # Accessing coefficients from the pipeline step
                    coefs = model.named_steps['lr'].coef_[0]
                    importances = pd.Series(abs(coefs), index=X_test.columns)
                
                top_features = importances.sort_values(ascending=False).head(5).to_string()
            except Exception as e:
                top_features = f"Could not extract importance: {e}"

            # 3. Document findings to file
            f.write(f"--- {name} ---\n{report}\nTop Features:\n{top_features}\n\n")

            results.append({"Model": name, "Accuracy": acc, "F1-Score": f1})
            
            # 4. Save model artifact
            joblib.dump(model, f"models/{name.lower()}.joblib")

    logging.info(f"Performance report saved to {report_path}")
    return results