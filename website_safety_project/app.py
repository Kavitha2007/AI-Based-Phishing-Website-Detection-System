from flask import Flask, request, jsonify, render_template
import pickle, re
from pathlib import Path

app = Flask(__name__)

# Load model
MODEL_PATH = Path(__file__).parent / 'model' / 'model.pkl'
with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

def extract_features(url):
    u = str(url).lower()
    return [
        len(u),
        sum(c.isdigit() for c in u),
        1 if u.startswith('https://') else 0,
        u.count('-'),
        u.count('@'),
        int(any(w in u for w in ['login','secure','update','verify','account','bank','paypal','free','click']))
    ]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/check', methods=['POST'])
def check():
    data = request.get_json()
    url = data.get('url', '').strip()
    if not url:
        return jsonify({'error': 'No URL provided'}), 400

    feats = extract_features(url)
    prob = model.predict_proba([feats])[0]
    pred = model.predict([feats])[0]
    label = 'Malicious' if int(pred) == 1 else 'Safe'
    confidence = float(max(prob))

    return jsonify({'url': url, 'prediction': label, 'confidence': confidence})

if __name__ == '__main__':
    app.run(debug=True)

