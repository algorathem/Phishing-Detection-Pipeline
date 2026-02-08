# Orchestrates the end-to-end pipeline, coordinating data flow from loading and engineering through to final model evaluation
from sklearn.model_selection import train_test_split
from data_loader import load_and_clean_data
from feature_engineering import engineer_features
from model_trainer import train_all_models
from evaluation import evaluate_models

def run_pipeline():
    # 1. Load and Clean
    df = load_and_clean_data('../data/phishing.db')
    
    # 2. Engineer Features
    df = engineer_features(df)
    
    # 3. Split Data (80/20 Stratified)
    X = df.drop('label', axis=1)
    y = df['label']
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # 4. Train
    trained_models = train_all_models(X_train, y_train)
    
    # 5. Evaluate
    evaluate_models(trained_models, X_test, y_test)

if __name__ == "__main__":
    run_pipeline()