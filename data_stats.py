import pandas as pd
import json

# 1. Load dataset
DATASET_PATH = "diabetes.csv"
data = pd.read_csv(DATASET_PATH)

# 2. Select only numeric columns (important for ML explainability)
numeric_columns = data.select_dtypes(include=["int64", "float64"]).columns

stats = {}

# 3. Compute statistics for each feature
for col in numeric_columns:
    stats[col] = {
        "mean": float(data[col].mean()),
        "std": float(data[col].std()),
        "25_percentile": float(data[col].quantile(0.25)),
        "50_percentile": float(data[col].quantile(0.50)),
        "75_percentile": float(data[col].quantile(0.75)),
        "min": float(data[col].min()),
        "max": float(data[col].max())
    }

# 4. Save to JSON
with open("data_stats.json", "w") as f:
    json.dump(stats, f, indent=4)

print("✅ data_stats.json generated successfully")
