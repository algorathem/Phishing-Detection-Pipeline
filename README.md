# AIIP 8 Technical Assessment: Phishing Detection Pipeline

## a. Full name (as in NRIC) and email address (stated in your application form).

Leck Kye-Cin, kleck001@e.ntu.edu.sg

## b. Overview of the submitted folder and the folder structure.

```text
aiip8-LECK-KYE-CIN-007Z/
├── data/
│   └── phishing.db            # Raw SQLite database containing web features
├── models/                    # Serialized model artifacts (.joblib)
│   ├── randomforest.joblib
│   ├── xgboost.joblib
│   ├── lightgbm.joblib
│   └── logisticregression.joblib
├── results/                   # Pipeline outputs and performance logs
│   └── model_performance_report.txt
├── src/                       # Source code directory
│   ├── main.py                # Pipeline entry point
│   ├── data_loader.py         # SQLite ingestion and cleaning
│   ├── feature_engineering.py # Feature creation and transformation
│   └── model_trainer.py       # Model training and diagnostic evaluation
├── .github/
│   └── workflows/
│       └── github-actions.yml # GitHub Actions CI/CD configuration
├── .gitignore                 # Files excluded from version control
├── eda.ipynb                  # Exploratory Data Analysis notebook
├── requirements.txt           # Python dependency list
├── run.sh                     # Bash script for one-click execution
└── README.md                  # Project documentation
```

## c. Instructions for executing the pipeline and modifying any parameters. 

The machine learning pipeline is fully automated and integrates all stages from data ingestion and feature engineering to model training and evaluation. Execution is managed through a single shell script to ensure reproducibility and ease of use.

### Pipeline Execution

To execute the complete pipeline, navigate to the project root directory and run the following command: ```./run.sh```

Windows users should execute the script using Git Bash to ensure compatibility.

During execution, the script automatically:

- Creates and activates a virtual environment

- Installs all required dependencies

- Runs the complete machine learning workflow without requiring further user input

### Pipeline Customization

The pipeline is modular and can be customized by editing files located in the ```src``` directory.

- Model Hyperparameters

Model hyperparameters are defined in ```src/model_trainer.py```. Parameters such as the number of estimators, maximum tree depth, and learning rate can be adjusted to explore different model configurations.

- Feature Engineering

Feature construction logic is implemented in ```src/feature_engineering.py```. This file may be modified to change how engineered features, including ObfuscationIndex and AgeCategory, are computed.

- Data Partitioning

The data splitting strategy is controlled in ```src/main.py```. Users may modify the test set proportion or enable stratified sampling to control class distribution during training and evaluation.

### Output Artifacts

Upon successful execution, the pipeline produces the following outputs:

- A model performance report saved in ```results/model_performance_report.txt```, including confusion matrices, AUC scores, and feature importance rankings.

- Trained models serialized in joblib format and stored in the models directory, ready for deployment or further analysis.

## d. Description of logical steps/flow of the pipeline. 
Step 1: Data Ingestion & Cleaning (data_loader.py)

* Establishes a connection to the phishing.db SQLite database.
* Loads raw data into a Pandas DataFrame.
* Cleaning: Handles missing values via imputation and drops the redundant Unnamed: 0 index column to prevent the model from generalizing on irrelevant row order data.

Step 2: Feature Engineering (feature_engineering.py)
* Maps raw DomainAgeMonths into an AgeCategory (0–3) to capture the non-linear risk spikes (0-12 months and 35-60 months) found during bivariate analysis.
* Calculates an ObfuscationIndex (ratio of LargestLineLength to LineOfCode) to identify "packed" payloads where malicious logic is hidden in single, oversized lines.
* Transforms categorical industry and hosting data into numerical formats using LabelEncoder for compatibility with ensemble algorithms.

Step 3: Data Preparation & Partitioning (main.py)

* Acts as the central hub, coordinating the flow of data between scripts.
* Executes a Stratified 80/20 Train-Test Split using stratify=y. This ensures both sets maintain the exact same ratio of phishing-to-legitimate samples, preventing evaluation bias.
* Implements a StandardScaler specifically for the Logistic Regression pipeline to ensure mathematical convergence.

Step 4: Training & Evaluation (model_trainer.py)
* Executes a parallel training loop across four algorithms: RandomForest, XGBoost, LightGBM, and Logistic Regression.
* Diagnostics: Generates a Confusion Matrix to monitor False Positives (critical for user experience) and calculates AUC-ROC and Average Precision to measure model separation power.

Step 5: Serialization & Audit
* Persists the trained models as .joblib files in the /models directory for future deployment.
* Outputs a comprehensive model_performance_report.txt in the /results folder, documenting the final audit trail for project review.

## e. Key Findings from EDA

1. There was an extra column (Unnamed: 0) in the dataset which contained the row indices. This had to be dropped to prevent generalisation on irrelevant data.
2. While there was a high probablity of phishing for newer domains, further bivariate analysis revealed that there was a secondary spike clustered around the mid-range, which could represent aged domains that have been purchased or hijacked for phishing campaigns. Binning was chosen over raw numerical input for the model to better capture this clustered, non-linear relationship.
3. There were outliers like long lines, which indicated potential script packing. Created the ObfuscationIndex, a ratio of LargestLineLength to LineOfCode. This identifies "packed" payloads where malicious logic is hidden in single, oversized lines to evade traditional scanners.
4. Multivariate heatmaps revealed high correlation between NoOfURLRedirect and NoOfSelfRedirect. Aggregated these into TotalRedirects. This reduces feature noise and prevents multi-collinearity issues, helping the stability of the model.

## f. Feature Processing Summary

The table below describes the final feature set utilized by the pipeline and the specific transformations applied.

| Feature Name | Type | Processing / Transformation | Purpose |
| :--- | :--- | :--- | :--- |
| **LineOfCode** | Numerical | Raw Count | Baseline measure of site complexity. |
| **NoOfiFrame** | Numerical | Raw Count | Identification of hidden/embedded malicious frames. |
| **NoOfImage** | Numerical | Raw Count | Measures visual "thinness" common in phishing sites. |
| **NoOfExternalRef**| Numerical | Raw Count | Detection of cross-site resource loading. |
| **Robots** | Binary | Boolean Flag | Presence of `robots.txt` (indicator of site maturity). |
| **IsResponsive** | Binary | Boolean Flag | Assessment of mobile-friendly layout/CSS maturity. |
| **DomainAgeMonths**| Numerical | Raw Count | Quantitative measure of domain longevity. |
| **ObfuscationIndex**| Engineered | `LargestLineLength / (LineOfCode + 1)` | Identifies encoded/packed malicious scripts. |
| **AgeCategory** | Categorical| Binned: 0 (New) to 3 (Old) | Captures non-linear risk spikes identified in EDA. |
| **TotalRedirects** | Numerical | `Sum(URLRedirects, SelfRedirects)` | Measures anomalous browser navigation patterns. |
| **Industry_Enc** | Categorical| Label Encoding | Numerical representation of the target industry. |
| **Hosting_Enc** | Categorical| Label Encoding | Numerical representation of the hosting provider. |

## g. Explanation of your choice of models for each machine learning task. 

The pipeline implements a multi-model ensemble approach to identify the most robust classifier for real-time phishing detection. Each model was selected to address specific challenges identified during EDA.
1. Random Forest Classifier

    Rationale: As a bagging ensemble method, Random Forest is highly resilient to outliers, such as the "long line" script anomalies identified in the dataset.

    Strength: It excels at capturing complex interactions between features like AgeCategory and ObfuscationIndex without requiring extensive feature scaling.

2. XGBoost (Extreme Gradient Boosting)

    Rationale: XGBoost was chosen for its superior handling of imbalanced datasets and its ability to optimize for specific loss functions (LogLoss).

    Strength: Its built-in regularization helps prevent overfitting on high-cardinality features like Industry_Enc, ensuring the model generalizes well to new, unseen URLs.

3. LightGBM (Light Gradient Boosting Machine)

    Rationale: LightGBM is optimized for speed and low memory usage, which is a critical requirement for a browser extension intended to run on end-user machines.

    Strength: Its leaf-wise growth strategy often yields higher accuracy on tabular data compared to traditional depth-wise trees.

4. Logistic Regression (Baseline)

    Rationale: A simple linear model was included to serve as a performance baseline.

    Strength: It provides high interpretability. By using a StandardScaler in the pipeline, we can analyze the model coefficients to verify that features like TotalRedirects are positively correlated with phishing risk as expected.

Final Selection Strategy

While all four models are trained, the pipeline evaluates them primarily on F1-Score and AUC-ROC.

F1-Score is prioritized because in a cybersecurity context, we must balance catching as many threats as possible (Recall) while avoiding "False Alarms" that disrupt the user's browsing experience (Precision).
AUC-ROC ensures the model maintains strong "Separation Power" even if the threshold for blocking a site is adjusted for higher security or higher user convenience.

## h. Evaluation of the models developed. Any metrics used in the evaluation should also be explained. 
The pipeline evaluates four distinct algorithms to identify the most robust classifier. All models were tested on a held-out 20% stratified split to ensure performance reflects the real-world distribution of phishing vs. legitimate sites.
| Model | Accuracy | F1-Score | AUC-ROC | Avg Precision | CV F1 (3-Fold) |
|-------|----------|----------|---------|---------------|----------------|
| RandomForest | 0.8529 | 0.8626 | 0.8994 | 0.8827 | 0.8566 |
| LightGBM | 0.8486 | 0.8592 | 0.9005 | 0.8858 | 0.8555 |
| XGBoost | 0.8457 | 0.8559 | 0.8947 | 0.8777 | 0.8552 |
| Logistic Regression | 0.7514 | 0.7748 | 0.7919 | 0.8085 | 0.7778 |
1. Metric Explanation

For a cybersecurity tool, standard "Accuracy" is insufficient. The following metrics were prioritized to ensure the model is fit for purpose:

    F1-Score (Primary Metric): This is the harmonic mean of Precision and Recall. In a browser extension context, we must balance the cost of a False Positive (blocking a legitimate site and causing user friction) against a False Negative (allowing a phishing site to steal credentials).

    AUC-ROC: Measures the model's "Separation Power." A score of ~0.90 for the ensemble models indicates an excellent ability to distinguish between classes regardless of the probability threshold.

    Average Precision (AP): This summarizes the Precision-Recall curve. Given that phishing datasets are often imbalanced, AP provides a better view of how the model performs on the "Positive" (Malicious) class specifically.

    3-Fold CV F1: Cross-Validation was used to confirm that the model generalizes well across different subsets of the data and is not merely "memorizing" the training set.

2. Model Performance Analysis

The results show that the tree-based ensemble models (RF, LightGBM, XGBoost) outperformed the Logistic Regression baseline by approximately 10%. This confirms the EDA hypothesis that phishing indicators—particularly the relationship between Domain Age and Obfuscation Index—are non-linear and require more complex decision boundaries.

## i. Other considerations for deploying the models developed. 
While performance metrics are critical, the following engineering factors must be considered for deploying the model as a real-time browser extension:
1. Final Model Choice: RandomForest

Despite the high speed of LightGBM, RandomForest is the recommended choice for initial deployment.

    Outlier Resilience: Our EDA identified significant outliers in script length. Random Forest's bagging approach is inherently more robust to these anomalies than gradient boosting, which may over-fit to extreme "long line" values.

    Stability: It achieved the highest F1-Score (0.8626) and the most consistent cross-validation results. In security, catching the threat accurately is the primary requirement.

2. Real-Time Inference Latency

A browser extension must not perceptibly delay page load times.

    Computational Efficiency: Since the model only utilizes 12 features, the inference time for a single site remains in the millisecond range.

    Resource Footprint: The serialized .joblib model is small enough to be bundled within a browser extension without significantly increasing the memory overhead of the host browser.

3. Model Explainability (XAI)

To maintain user trust, the extension should ideally explain why a site was blocked.

    Feature Importance: Our pipeline tracks which features (e.g., ObfuscationIndex or NoOfExternalRef) contributed most to a block. This transparency helps technical users understand the risk profile of a flagged URL.

4. Concept Drift & Retraining

Phishing tactics evolve rapidly.

    Monitoring: The pipeline is designed to be retrained as new labeled data becomes available via the phishing.db.

    Feedback Loop: Future versions could include a "Report False Positive" button to collect new samples, which would be fed back into the Step 1: Data Ingestion phase to improve future model versions.
