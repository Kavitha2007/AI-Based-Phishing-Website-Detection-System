# AI-Powered Website Safety Checker (Full Project)

## What is this?
A small web application that demonstrates a pipeline for detecting whether a URL is safe or malicious.
This repository includes:
- A simple Flask backend (`app.py`) that loads a pre-trained ML model to classify URLs.
- A small `train_model.py` that generates synthetic data, trains a RandomForest model, and saves it as `model.pkl`.
- A frontend (HTML/CSS/JS) which calls the backend API and shows results. If the URL is predicted **Safe**, an "Open Link" button appears.
- Sample dataset `dataset/sample_urls.csv`.

## Run locally (recommended)
1. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate   # Linux / macOS
   venv\Scripts\activate    # Windows
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the Flask app:
   ```
   python app.py
   ```
   The app will be available at `http://127.0.0.1:5000/`

## Files
- `app.py` - Flask web server with `/` (UI) and `/api/check` endpoint.
- `model/train_model.py` - script used to create a synthetic dataset, train a model, and save `model/model.pkl`.
- `model/model.pkl` - the trained model used by `app.py`.
- `templates/index.html` and static assets for the frontend.
- `dataset/sample_urls.csv` - example URLs with labels.

## Notes
- The ML model is trained on synthetic features and is for demonstration only. For a production system, train with real labeled data and stronger feature extraction.
- Use caution when opening links; this demo does not sandbox opened URLs beyond opening them in a new tab.
