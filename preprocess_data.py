import re
import pandas as pd
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from slang_dict import indonesian_slang_map

# Initialize the Sastrawi Stemmer (takes a moment to load)
print("Initializing Indonesian Stemmer...")
factory = StemmerFactory()
stemmer = factory.create_stemmer()

def clean_indonesian_text(text):
    if not isinstance(text, str):
        return ""
    
    # 1. Convert to lowercase
    text = text.lower()
    
    # 2. Remove Twitter handles (@username) and URLs
    text = re.sub(r"@[A-Za-z0-9_]+", "", text)
    text = re.sub(r"https?://[A-Za-z0-9./]+", "", text)
    
    # 3. Remove hashtags and special symbols (keeping only words and basic spaces)
    text = re.sub(r"#[A-Za-z0-9_]+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    
    # 4. Tokenize words to normalize abbreviations/slang
    words = text.split()
    normalized_words = [indonesian_slang_map.get(word, word) for word in words]
    
    # Recombine words temporarily
    cleaned_text = " ".join(normalized_words)
    
    # 5. Stem the text back to Indonesian root words (e.g., 'mendukung' -> 'dukung')
    stemmed_text = stemmer.stem(cleaned_text)
    
    # 6. Clean up excess whitespace
    final_text = re.sub(r"\s+", " ", stemmed_text).strip()
    
    return final_text

# Load the raw dataset you just generated today
raw_file = "raw_indonesian_sentiment_20260523.csv"
print(f"Loading {raw_file}...")
df = pd.read_csv(raw_file)

# Apply the cleaning pipeline to the text column
print("Processing text entries (this may take a minute due to stemming rules)...")
df['cleaned_text'] = df['text'].apply(clean_indonesian_text)

# Drop any rows where text became completely empty after cleaning
df = df[df['cleaned_text'] != ""]

# Save the polished output
cleaned_file = "cleaned_indonesian_sentiment.csv"
df.to_csv(cleaned_file, index=False, encoding='utf-8')

print(f"\n✨ Preprocessing Complete! File saved as '{cleaned_file}'")
print("\nSample Preview:")
print(df[['text', 'cleaned_text']].head(3))