"""Check a URL. Usage: python predict.py <url>"""
import sys

import joblib
import pandas as pd

from features import extract

if len(sys.argv) != 2:
    sys.exit("Usage: python predict.py <url>")
model = joblib.load("model.joblib")
risk = model.predict_proba(pd.DataFrame([extract(sys.argv[1])]))[0][1]
verdict = "SUSPICIOUS" if risk >= 0.5 else "LIKELY SAFE"
print(f"{verdict} (risk score: {risk:.0%})")
