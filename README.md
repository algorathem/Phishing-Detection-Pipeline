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
(add flowchart)

## e. Overview of key findings from the EDA 

Based on the analysis in `eda.ipynb`, the following insights guided the pipeline design:

* **Aged Domain Risk:** A bimodal distribution was discovered where domains aged **0-12 months** and **35-60 months** showed higher phishing frequencies.
* **Redundancy:** High correlation was found between `NoOfURLRedirect` and `NoOfSelfRedirect`.
* **HTML Anomalies:** Phishing sites frequently exhibited extreme values in `LineOfCode` and `LargestLineLength`, suggesting the use of obfuscated scripts.

## f. Describe how the features in the dataset are processed (summarized in a table). 

## g. Explanation of your choice of models for each machine learning task. 

1. **Obfuscation Index:** A custom feature calculated as  to identify scripts designed to hide malicious payloads.
2. **Domain Age Binning:** Continuous `DomainAgeMonths` was binned into an `AgeCategory` to capture the non-linear risk spikes identified in EDA.
3. **Total Redirects:** Combined `NoOfURLRedirect` and `NoOfSelfRedirect` into a single feature to reduce dimensionality and noise.

## h. Evaluation of the models developed. Any metrics used in the evaluation should also be explained. 

Four models were selected to compare linear and ensemble-based approaches:

| Model | Accuracy | F1-Score | Suitability |
| --- | --- | --- | --- |
| **Random Forest** | 0.85 | 0.86 | Best at handling non-linear features. |
| **XGBoost** | 0.85 | 0.86 | Highly efficient and accurate. |
| **LightGBM** | 0.85 | 0.86 | Optimized for speed and low-latency. |
| **Logistic Regression** | 0.75 | 0.77 | Baseline; proved data is non-linear. |

## Other considerations for deploying the models developed. 

For a real-time browser extension, **LightGBM** or **XGBoost** are recommended due to their high F1-scores and efficient inference times. While **Logistic Regression** is slightly less accurate, its minimal memory footprint makes it a viable candidate for extremely resource-constrained environments.
