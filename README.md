# SIF - Scan, Identify, Flag

A hybrid URL threat detection system designed to identify phishing and impersonation indicators, with a focus on Saudi organizations.

## Features

- Rule-based URL analysis
- Machine learning classification
- Local threat intelligence matching
- Saudi organization impersonation detection
- Arabic and English interface
- Light and dark modes
- Responsive interface
- Downloadable analysis reports

## Machine Learning

Dataset: PhiUSIIL Phishing URL Dataset (UCI).

Model: Logistic Regression with character-level TF-IDF.

Dataset used: 20,000 URLs.
Training samples: 16,492.
Testing samples: 3,508.
Test accuracy: approximately 99%.

These results apply to the selected test dataset and do not guarantee real-world detection accuracy.

## Setup

Install the dependencies:

    python -m pip install -r requirements.txt

Download the PhiUSIIL dataset separately from UCI and place the CSV file in the project directory.

Train the model:

    python train_model.py

For permitted personal or educational use, download the threat feed:

    python ti_scanner.py

Run the application:

    python -m streamlit run app.py

## Limitations

SIF performs passive URL assessment without visiting submitted websites. A low-risk result does not guarantee safety.

The community threat feed requires periodic updates and is subject to the provider's terms of use.

This project is an educational prototype, not a production security service.

## Developer

Reyouf Alotaibi
Computer Science
