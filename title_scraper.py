import requests
from bs4 import BeautifulSoup
import random
import string

def generate_random_filename(length=8):
    """Generate a random filename with .txt extension"""
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(length))
    return f"scraped_titles_{random_name}.txt"

def scrape_page_title(url):
    """Scrape the title of a webpage"""
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        title = soup.title.string.strip() if soup.title else "No title found"
        return title
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    # Example URLs to scrape
    urls = [
        "https://www.python.org",
        "https://www.github.com",
        "https://httpbin.org/html",
        "https://www.wikipedia.org"
    ]
    
    # Generate a random filename
    output_filename = generate_random_filename()
    
    # Scrape titles and save to file
    with open(output_filename, 'w', encoding='utf-8') as f:
        f.write("Scraped Page Titles\n")
        f.write("=" * 50 + "\n\n")
        
        for url in urls:
            print(f"Scraping: {url}")
            title = scrape_page_title(url)
            f.write(f"URL: {url}\n")
            f.write(f"Title: {title}\n\n")
    
    print(f"\nScraping complete! Results saved to: {output_filename}")
    return output_filename

if __name__ == "__main__":
    main()