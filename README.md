Phishing URL Detector

Random Forest model that flags suspicious URLs using 15 features of the URL text.

## Run
    pip install -r requirements.txt
    python train.py
    python predict.py "http://secure-login.example.com/verify?id=1"

`train.py` downloads the public dataset from
github.com/faizann24/Using-machine-learning-to-detect-malicious-URLs
(labels: good / bad, where "bad" means malicious, including phishing).

## Limitations
Educational project. It reads only the URL text, so do not rely on it for real security decisions.

