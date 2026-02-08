# Evaluates model performance using Precision, Recall, and F1-score; identifies the most significant features contributing to phishing detection.
from sklearn.metrics import classification_report
import pandas as pd
import matplotlib.pyplot as plt
import os

def evaluate_models(models, X_test, y_test):
    # ensure the results directory exists
    results_dir = '../results'
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)

    report_path = os.path.join(results_dir, 'model_performance_report.txt')
    
    with open(report_path, 'w') as f:
        for name, model in models.items():
            y_pred = model.predict(X_test)
            
            # 1. Generate Terminal Output
            header = f"\n--- {name} Results ---"
            report = classification_report(y_test, y_pred)
            print(header)
            print(report)
            
            # 2. Save to File
            f.write(header + "\n")
            f.write(report + "\n")
            
            # 3. Feature Importance Analysis
            importances = pd.Series(model.feature_importances_, index=X_test.columns)
            top_3 = importances.sort_values(ascending=False).head(3)
            
            feat_msg = f"Top 3 Features for {name}:\n{top_3}\n"
            print(feat_msg)
            f.write(feat_msg + "\n" + "="*30 + "\n")

    print(f"\n[SUCCESS] Results saved to {os.path.abspath(report_path)}")