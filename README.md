# Indonesian Political Sentiment Analysis Pipeline: Ahok vs. Sherly Annavita

An end-to-end Python-based Natural Language Processing (NLP) data pipeline designed to scrape, preprocess, analyze, and visualize real-time Indonesian public sentiment regarding potential political figures (Basuki Tjahaja Purnama/Ahok and Sherly Annavita). 

This repository showcases a modular architecture built to tackle the distinct linguistic complexities of Indonesian social media discourse, including aggressive structural slang, abbreviations, and word stemming.

## *Result*
<img width="3000" height="1800" alt="image" src="https://github.com/user-attachments/assets/56367921-50b2-4b74-ade8-e6b50a9ea4bc" />


---

## 🏗️ System Architecture Pipeline

The project follows a decoupling strategy, breaking the workflow down into four sequential, independent phases to ensure maintainability and processing clarity:

[Phase 1: Data Acquisition] ──► Selenium & BeautifulSoup (Session Extraction via Chronological Feeds)

▼

[Phase 2: Preprocessing]     ──► Regex Cleaning, Slang Normalization Dictionary & Sastrawi Stemming

▼

[Phase 3: Sentiment Engine]  ──► Lexicon-Based Valency Matrix with Target Negation Logic

▼

[Phase 4: Visualization]     ──► Data Aggregation & Seaborn Multi-Class Distribution Dashboard

---

## 🛠️ Installation & Environment Setup

This project was built and validated on Windows using a virtual environment (`venv`).

1. **Clone the repository:**
```bash
   git clone [https://github.com/Dramaniako/sentiment-analysis_Ahok-Sherly.git](https://github.com/Dramaniako/sentiment-analysis_Ahok-Sherly.git)
   cd indonesian-political-sentiment
```
2. **Initialize and activate your virtual environment:**
```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1
```
3. **Install dependencies:**
```bash
   pip install -r requirements.txt
```
4. **Configure Local Environment Credentials:**
- Copy the template: cp config.json.example config.json
- Open config.json and insert your active browser X auth_token session cookie.

---

## 🚀 Execution Guide
Run each script sequentially to move data down the processing pipeline:

```bash
# Step 1: Extract live data from the web
python acquire_political_sentiment.py

# Step 2: Normalize colloquial dialects and stem words
python preprocess_data.py

# Step 3: Run the text valency evaluation matrix
python analyze_sentiment.py

# Step 4: Render distribution graphs
python visualize_sentiment.py```
```
---

## 📊 Evaluation & Critical Analytical Nuance
As a rigorous data showcase, this prototype highlights core statistical behavior and data constraints common in production environments:

1. Sample Disparity (Volumetric Bias)
Initial extractions highlight a steep volume contrast between highly visible, long-standing historical figures (Ahok) and localized digital motivators (Sherly Annavita). Comparing percentages on uneven baseline sizes provides an excellent study in data normalization.

2. The Nuance of Indonesian Sarcasm (Sarkasme)
Rule-based lexicons treat literal definitions at face value. In Indonesian political discourse, high-valence positive words (hebat, mantap) are frequently deployed as ironic expressions.

3. Structural Information Noise
Unfiltered real-time feeds draw large quantities of institutional content (news portals, automatic content syndicators). This results in a massive concentration of "Neutral" labels, effectively drowning out raw human sentiment.

---

## 🔮 Future Roadmap Upgrades
- Transformer Core Deployment: Replace the local lexicon engine with an explicit pre-trained transformer architecture model like IndoBERT to naturally process linguistic context, conversational shifts, and complex local irony.
- Volume Equalization: Implement strict target volume parameters and search-term expansion logic to guarantee equal sample balancing across target candidates.
- Heuristic Bot Filtering: Integrate text similarity filters and account metadata checking (df.drop_duplicates()) to separate coordinated booster assets from genuine human conversations.
---

## Step 3: Push to GitHub

Now you can finalize your project. Run these standard commands in your PowerShell window to upload the project:

```powershell
git init
git add .
git commit -m "Initial commit: complete Indonesian sentiment pipeline"
# Link your remote repository and push
git remote add origin https://github.com/Dramaniako/sentiment-analysis_Ahok-Sherly.git
git branch -M main
git push -u origin main
```
