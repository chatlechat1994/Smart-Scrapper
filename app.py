import csv
from scraper import get_page_html, parse_book_data

def export_to_csv(data, filename="output_results.csv"):
    """Writes the scraped data into a structured CSV file."""
    if not data:
        print("No data available to export.")
        return

    fields = ["title", "price", "currency"]
    
    try:
        with open(filename, mode="w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(data)
        print(f"Extraction successful. Data saved to {filename}")
    except IOError as error:
        print(f"File system error: {error}")

def main():
    target_url = "http://books.toscrape.com/"
    print("Initializing scraper...")

    html_raw = get_page_html(target_url)
    
    if html_raw:
        extracted_books = parse_book_data(html_raw)
        print(f"Found {len(extracted_books)} items.")
        
        export_to_csv(extracted_books)
    else:
        print("Process aborted due to connection issues.")

if __name__ == "__main__":
    main()