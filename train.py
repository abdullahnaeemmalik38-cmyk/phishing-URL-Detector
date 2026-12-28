"""Train and evaluate the model. Usage: python train.py"""
import urllib.request
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

from features import clean, extract

DATA_URL = ("https://raw.githubusercontent.com/faizann24/"
            "Using-machine-learning-to-detect-malicious-URLs/master/data/data.csv")

if not Path("data.csv").exists():
    urllib.request.urlretrieve(DATA_URL, "data.csv")

df = pd.read_csv("data.csv", on_bad_lines="skip").dropna()
df["url"] = df["url"].map(clean)
df = df.drop_duplicates("url")
y = (df["label"] == "bad").astype(int)
u_train, u_test, y_train, y_test = train_test_split(
    df["url"], y, test_size=0.2, stratify=y, random_state=42)

# Safe URLs in this dataset nearly all have a path, so bare domains such as
# google.com looked suspicious. Add bare safe domains to the TRAINING data only.
hosts = u_train[y_train == 0].str.split("/").str[0].drop_duplicates()
u_train = pd.concat([u_train, hosts])
y_train = pd.concat([y_train, pd.Series(0, index=hosts.index)])

X_train = pd.DataFrame([extract(u) for u in u_train])
X_test = pd.DataFrame([extract(u) for u in u_test])
model = RandomForestClassifier(n_estimators=60, min_samples_leaf=3,
                               class_weight="balanced", n_jobs=-1, random_state=42)
model.fit(X_train, y_train)
pred = model.predict(X_test)

print("Rows:", len(df), "Malicious:", int(y.sum()))
print(classification_report(y_test, pred, target_names=["good", "bad"], digits=3))
print(confusion_matrix(y_test, pred))
print(sorted(zip(model.feature_importances_.round(3), X_train.columns), reverse=True)[:5])
joblib.dump(model, "model.joblib", compress=3)