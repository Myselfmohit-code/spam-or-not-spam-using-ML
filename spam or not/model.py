import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

print("Loading dataset...")
df = pd.read_csv("spam_or_not_spam.csv", encoding='latin-1')

# We know setup_data.py maps columns to 'label' and 'email' 
# Drop any missing values just in case
df.dropna(inplace=True)

# Split data
X = df['email']
y = df['label']

print("Splitting data...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Pipeline
model = Pipeline([
    ('tfidf', TfidfVectorizer()),
    ('clf', MultinomialNB())
])

print("Training model...")
# Train
model.fit(X_train, y_train)

print("Evaluating model...")
# Evaluate Accuracy
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("====================================")
print(f"Model Accuracy: {accuracy * 100:.2f}%")
print("====================================")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["Not Spam", "Spam"]))

# Save model
print("\nSaving model...")
with open("spam_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved successfully to spam_model.pkl!")
