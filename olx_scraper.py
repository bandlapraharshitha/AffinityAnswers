# To run this, you need to install the libraries:
# pip install requests beautifulsoup4

import requests
from bs4 import BeautifulSoup
import time

def scrape_olx_for_car_covers():
    """
    Scrapes the OLX India website for "car cover" listings and saves the
    results to a text file.
    """
    
    url = 'https://www.olx.in/items/q-car-cover'

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }

    try:
        print(f"Fetching data from {url}...")
        page = requests.get(url, headers=headers)
        
        if page.status_code == 200:
            print("Successfully fetched the page.")
            
            soup = BeautifulSoup(page.content, 'html.parser')
          
            listing_items = soup.find_all('li', class_='_2udbE')
            
            if not listing_items:
                print("No listings found on the page. The class names might have changed.")
                return

            with open('olx_results.txt', 'w', encoding='utf-8') as file:
                file.write("OLX Car Cover Search Results\n")
                file.write("==============================\n\n")

                for item in listing_items:
                    title = item.find('span', class_='_2tWn3')
                    
                    price = item.find('span', class_='_89yzn')

                    location = item.find('span', class_='_2FRXm')
                    
                    if title and price and location:
                        item_title = title.get_text(strip=True)
                        item_price = price.get_text(strip=True)
                        item_location = location.get_text(strip=True)
                        
                        print(f"Item: {item_title}")
                        print(f"Price: {item_price}")
                        print(f"Location: {item_location}")
                        print("-" * 20)
                        
                        file.write(f"Item: {item_title}\n")
                        file.write(f"Price: {item_price}\n")
                        file.write(f"Location: {item_location}\n\n")

            print("\nScraping complete! The results are saved in 'olx_results.txt'.")

        else:
            print(f"Failed to fetch the page. Status code: {page.status_code}")
            print("This could be due to a temporary issue or a website block.")

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    scrape_olx_for_car_covers()
