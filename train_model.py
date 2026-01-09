import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from ml.feature_extractor import extract_features

# Load dataset
data = pd.read_csv(
    "phishing.csv",
    encoding="latin1",
    engine="python",
    on_bad_lines="skip"
)

# Normalize column names
data.columns = data.columns.str.strip().str.lower()

# Detect columns
url_col = None
label_col = None

for col in data.columns:
    if col in ["url", "domain", "website", "link"]:
        url_col = col
    if col == "label":
        label_col = col

print("Using URL column:", url_col)
print("Using LABEL column:", label_col)

# ✅ CLEAN (MINIMAL & CORRECT)
data = data.dropna(subset=[url_col, label_col])

# Convert label to int (0 / 1)
data[label_col] = data[label_col].astype(int)

print("Final rows:", len(data))
print("Label distribution:")
print(data[label_col].value_counts())

# Feature extraction
X = data[url_col].astype(str).apply(extract_features).tolist()
y = data[label_col]

# Train-test split (NOW IT WILL WORK)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

print("✅ Model Accuracy:", model.score(X_test, y_test))

# Save model
joblib.dump(model, "model/phishing_model.pkl")
print("🎉 Model saved successfully!")
