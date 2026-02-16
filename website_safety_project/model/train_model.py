# Simple script to generate synthetic features from URLs, train a RandomForestClassifier,
# and save the model to model.pkl

import re, random, pickle
import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

def extract_features(url):
    u = url.lower()
    features = {}
    features['length'] = len(u)
    features['count_digits'] = sum(c.isdigit() for c in u)
    features['has_https'] = 1 if u.startswith('https://') else 0
    features['count_hyphen'] = u.count('-')
    features['count_at'] = u.count('@')
    suspicious_words = ['login','secure','update','verify','account','bank','paypal','free','click']
    features['suspicious_word'] = int(any(w in u for w in suspicious_words))
    return features

# Read sample CSV if available, otherwise create synthetic data
base = Path(__file__).resolve().parents[1]
sample_csv = base / 'dataset' / 'sample_urls.csv'
rows = []
if sample_csv.exists():
    df = pd.read_csv(sample_csv)
    for _, r in df.iterrows():
        feats = extract_features(r['url'])
        feats['label'] = int(r['label'])
        feats['url'] = r['url']
        rows.append(feats)
# augment with synthetic data
for i in range(200):
    # generate synthetic URL patterns
    if random.random() < 0.5:
        # benign
        url = 'https://www.' + ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=random.randint(5,12))) + '.com'
        label = 0
    else:
        # maliciousish
        url = 'http://' + ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=random.randint(5,10)))
        if random.random() < 0.6:
            url += '-secure'
        url += random.choice(['.xyz', '.com', '-login.net', '.info'])
        label = 1
    feats = extract_features(url)
    feats['label'] = label
    feats['url'] = url
    rows.append(feats)

df2 = pd.DataFrame(rows)
X = df2[['length','count_digits','has_https','count_hyphen','count_at','suspicious_word']]
y = df2['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)
preds = clf.predict(X_test)
print('Accuracy:', accuracy_score(y_test, preds))
print(classification_report(y_test, preds))

model_path = base / 'model' / 'model.pkl'
with open(model_path, 'wb') as f:
    pickle.dump(clf, f)
print('Model saved to', model_path)
