# Implements and trains three distinct models (Random Forest, XGBoost, and LightGBM) to compare performance and suitability for the browser extension.
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier

def train_all_models(X_train, y_train):
    # Define the 3 required models
    models = {
        "RandomForest": RandomForestClassifier(n_estimators=100, random_state=42),
        "XGBoost": XGBClassifier(use_label_encoder=False, eval_metric='logloss'),
        "LightGBM": LGBMClassifier(random_state=42)
    }
    
    for name, model in models.items():
        model.fit(X_train, y_train)
        print(f"Finished training {name}")
        
    return models