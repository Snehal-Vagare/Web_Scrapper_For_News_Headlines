
# Times of India News Headlines Scraper


import requests                 # For downloading webpage HTML
from bs4 import BeautifulSoup   # For parsing and extracting text from HTML

# Function: get_headlines

def get_headlines(url, tag, class_name=None):
    # Download the webpage HTML
    html = requests.get(url).text
    
    # Parse HTML using BeautifulSoup
    soup = BeautifulSoup(html, "html.parser")

    # Find elements based on tag and optional class name
    if class_name:
        elements = soup.find_all(tag, class_=class_name)
    else:
        elements = soup.find_all(tag)

    # Extract text from HTML elements and return as list
    return [el.get_text(strip=True) for el in elements]



print("📡 Scraping Times of India headlines...")

# URLs for Times of India homepage and latest news
homepage = "https://timesofindia.indiatimes.com/"
latest_news = "https://timesofindia.indiatimes.com/briefs"

# Get headlines from homepage and latest news page
# Homepage headlines: <span class="w_tle">
# Latest news headlines: <h2>
headlines = get_headlines(homepage, 'span', 'w_tle') + get_headlines(latest_news, 'h2')

# Remove duplicate headlines
headlines = list(set(headlines))

# Save headlines to a text file
with open("toi_headlines.txt", "w", encoding="utf-8") as f:
    for h in headlines:
        f.write(h + "\n")

# Show confirmation message
print(f"Saved {len(headlines)} headlines to 'toi_headlines.txt'")
