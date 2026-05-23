import time
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import json
import os

# 1. Load config safely
if os.path.exists("config.json"):
    with open("config.json") as f:
        config = json.load(f)
    AUTH_TOKEN = config.get("auth_token")
else:
    AUTH_TOKEN = "PASTE_YOUR_TOKEN_HERE"

# 2. Define our targets using standard X Advanced Search URL formats
targets = {
    "Ahok": "https://x.com/search?q=(Ahok%20OR%20%22Basuki%20Tjahaja%20Purnama%22%20OR%20BTP)%20(capres%20OR%20cawapres%20OR%20presiden%20OR%20pilpres)&f=live",
    "Sherly": "https://x.com/search?q=(%22Sherly%20Annavita%22%20OR%20%22Sherly%20Annavita%20Rahmi%22)%20(capres%20OR%20cawapres%20OR%20presiden%20OR%20pilpres)&f=live"
}

def setup_browser_with_cookie():
    """Initializes a headless browser and injects the authentication cookie."""
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Runs quietly in the background
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    
    # We must load x.com once before injecting cookies for that domain
    driver.get("https://x.com")
    time.sleep(2)
    
    # Inject your live session cookie
    driver.add_cookie({"name": "auth_token", "value": AUTH_TOKEN, "domain": ".x.com"})
    return driver

def scrape_tweets_via_scroll(driver, search_url, candidate_name, scroll_limit=15):
    print(f"\n--- Harvesting Data for: {candidate_name} ---")
    driver.get(search_url)
    time.sleep(4)  # Allow page to render dynamically
    
    records = []
    seen_texts = set()
    
    for i in range(scroll_limit):
        # Parse the loaded page chunk using BeautifulSoup
        soup = BeautifulSoup(driver.page_source, "html.parser")
        
        # X places every single individual post inside a standard 'article' tag
        tweets = soup.find_all("article", {"data-testid": "tweet"})
        
        for tweet in tweets:
            try:
                # Target the unique structural block containing tweet text
                text_element = tweet.find("div", {"data-testid": "tweetText"})
                time_element = tweet.find("time")
                
                if text_element and time_element:
                    tweet_text = text_element.get_text()
                    timestamp = time_element['datetime']
                    
                    # Prevent duplicates from double-counting during scrolling
                    if tweet_text not in seen_texts:
                        seen_texts.add(tweet_text)
                        records.append({
                            "timestamp": timestamp,
                            "text": tweet_text,
                            "target_candidate": candidate_name
                        })
            except Exception:
                continue  # Skip damaged or incomplete HTML chunks gracefully
                
        # Scroll down to pull the next dynamic batch of data
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        print(f"Scroll batch {i+1}/{scroll_limit} processed... Found {len(records)} unique posts.")
        time.sleep(2.5)  # Natural delay to prevent hitting rate limits
        
    return pd.DataFrame(records)

# Execute Pipeline
try:
    browser_instance = setup_browser_with_cookie()
    
    ahok_data = scrape_tweets_via_scroll(browser_instance, targets["Ahok"], "Ahok")
    sherly_data = scrape_tweets_via_scroll(browser_instance, targets["Sherly"], "Sherly")
    
    # Merge and export
    master_dataset = pd.concat([ahok_data, sherly_data], ignore_index=True)
    
    if not master_dataset.empty:
        output_file = f"raw_indonesian_sentiment_{datetime.now().strftime('%Y%m%d')}.csv"
        master_dataset.to_csv(output_file, index=False, encoding='utf-8')
        print(f"\n🚀 Success! Dataset saved as '{output_file}' with {len(master_dataset)} raw records.")
    else:
        print("\n❌ Process finished, but no records were found. Check your browser auth_token.")

finally:
    browser_instance.quit()