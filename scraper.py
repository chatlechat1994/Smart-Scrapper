import requests
from bs4 import BeautifulSoup

def get_page_html(url):
    """Fetches the raw HTML content from a given URL."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as error:
        print(f"Network error occurred: {error}")
        return None

def parse_book_data(html):
    """Extracts book titles and prices from the HTML content."""
    if not html:
        return []

    soup = BeautifulSoup(html, "html.parser")
    book_list = []
    
    # Selecting all product containers
    articles = soup.find_all("article", class_="product_pod")

    for article in articles:
        try:
            title = article.h3.a["title"]
            # Extract price and handle the encoding for the currency symbol
            price_text = article.find("p", class_="price_color").text
            
            # Cleaning the price string to keep only numeric values
            price_value = "".join(char for char in price_text if char.isdigit() or char == ".")
            
            book_list.append({
                "title": title,
                "price": price_value,
                "currency": "GBP"
            })
        except (AttributeError, TypeError):
            # Skip if a specific element is missing
            continue
            
    return book_list