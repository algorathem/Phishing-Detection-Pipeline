# Transforms raw attributes into predictive signals, including 'ObfuscationIndex' calculation and categorical encoding for 'Industry' and 'HostingProvider'.
from sklearn.preprocessing import LabelEncoder
import re

from sklearn.preprocessing import LabelEncoder
import re

def clean_feature_names(df):
    """Removes special JSON characters to satisfy LightGBM requirements."""
    # This replaces [ ], { }, :, and " with an underscore
    df.columns = [re.sub(r'[\[\]{}":, ]', '_', col) for col in df.columns]
    return df

def engineer_features(df):
    # 1. Clean column names first to prevent LightGBM crashes
    df = clean_feature_names(df)

    # 2. Create Obfuscation Index (Ratio of max line length to total lines)
    # Adding 1 to denominator avoids division by zero errors
    df['ObfuscationIndex'] = df['LargestLineLength'] / (df['LineOfCode'] + 1)
    
    # 3. Encode categorical strings into numeric values
    le = LabelEncoder()
    df['Industry'] = le.fit_transform(df['Industry'].astype(str))
    df['HostingProvider'] = le.fit_transform(df['HostingProvider'].astype(str))
    
    return df