import requests
from bs4 import BeautifulSoup

def scrape_website(url):                   #Scrapes news headlines and links from a static website.
    try:
        # Step 1: Send an HTTP request to the URL
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        # Step 2: Parse the HTML content using Beautiful Soup
        soup = BeautifulSoup(response.content, 'html.parser')

        # Step 3: Find the elements containing the data
        # Let's assume the headlines are in <h2> tags with a specific class, and the links are inside <a> tags
        headlines = soup.find_all('h2', class_='entry-title')
        
        # Print the extracted data
        print(f"--- Headlines from {url} ---")
        for headline in headlines:
            link = headline.find('a')['href']
            text = headline.find('a').get_text(strip=True)
            print(f"Title: {text}\nLink: {link}\n")

    except requests.exceptions.RequestException as e:
        print(f"Error during request: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

# Main function
if __name__ == "__main__":
    website_url = "https://example.com"
    scrape_website(website_url)