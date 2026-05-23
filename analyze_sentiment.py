import pandas as pd

# Define a localized political sentiment weight dictionary (Range: -5 to +5)
indonesian_lexicon = {
    # Positive political indicators
    "dukung": 4, "pilih": 4, "hebat": 4, "bagus": 3, "presiden": 2, "pemimpin": 3,
    "maju": 3, "jujur": 5, "bersih": 4, "mantap": 4, "setuju": 3, "idola": 4,
    "cerdas": 4, "tegas": 4, "baik": 3, "menang": 3, "mampu": 3, "bisa": 2,
    
    # Negative political indicators
    "kecewa": -4, "benci": -5, "korupsi": -5, "gagal": -4, "tolak": -4, "buruk": -3,
    "salah": -2, "bohong": -4, "marah": -3, "asing": -2, "antek": -3, "ribut": -2,
    "kasus": -2, "penjara": -3, "munafik": -4, "lemah": -3, "kalah": -2, "rusak": -3
}

# Negation list that flips the valence of the following word
NEGATION_WORDS = {"tidak", "bukan", "belum", "kurang", "jangan"}

def calculate_indonesian_sentiment(text):
    if not isinstance(text, str):
        return 0, "Neutral"
    
    words = text.split()
    total_score = 0
    negate_next = False
    
    for i, word in enumerate(words):
        # Check if current word flips the sentiment of the next word
        if word in NEGATION_WORDS:
            negate_next = True
            continue
            
        if word in indonesian_lexicon:
            word_score = indonesian_lexicon[word]
            
            # Apply negation logic if flagged by the previous word
            if negate_next:
                word_score = -word_score
                negate_next = False  # Reset flag
                
            total_score += word_score
        else:
            # Keep flag moving for 1 step even if word isn't in lexicon immediately
            negate_next = False

    # Classification logic thresholding
    if total_score > 0:
        sentiment_label = "Positive"
    elif total_score < 0:
        sentiment_label = "Negative"
    else:
        sentiment_label = "Neutral"
        
    return total_score, sentiment_label

# Load the cleaned dataset
cleaned_file = "cleaned_indonesian_sentiment.csv"
print(f"Loading preprocessed file: {cleaned_file}...")
df = pd.read_csv(cleaned_file)

# Apply scoring algorithm
print("Calculating sentiment vector calculations...")
results = df['cleaned_text'].apply(calculate_indonesian_sentiment)

# Unpack results into distinct structural columns
df['sentiment_score'] = [r[0] for r in results]
df['sentiment_label'] = [r[1] for r in results]

# Output summary data grouped by target candidates
print("\n=== RAW PUBLIC SENTIMENT METRICS ===")
summary = df.groupby(['target_candidate', 'sentiment_label']).size().unstack(fill_value=0)
print(summary)

# Save classified output for visualization steps
scored_file = "scored_indonesian_sentiment.csv"
df.to_csv(scored_file, index=False, encoding='utf-8')
print(f"\n🚀 Classification complete! Scored data saved as '{scored_file}'")