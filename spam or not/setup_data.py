import pandas as pd
import urllib.request

# Download the popular SMS Spam Collection dataset
url = "https://raw.githubusercontent.com/mohitgupta-omg/Kaggle-SMS-Spam-Collection-Dataset-/master/spam.csv"
urllib.request.urlretrieve(url, "spam.csv")

# Read with appropriate encoding
df = pd.read_csv("spam.csv", encoding='latin-1')

# The downloaded CSV has v1 (label) and v2 (text) along with some unnamed columns.
# We map them to the expected 'label' and 'email' columns.
df = df[['v1', 'v2']]
df.rename(columns={'v1': 'label', 'v2': 'email'}, inplace=True)

# Map labels to 0 and 1, though the notebook will also handle strings if present
df['label'] = df['label'].map({'ham': 0, 'spam': 1})

# Save it to the filename expected by the notebook
df.to_csv("spam_or_not_spam.csv", index=False)
print("Created spam_or_not_spam.csv successfully!")
