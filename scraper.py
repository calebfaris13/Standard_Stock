import requests
from bs4 import BeautifulSoup

# Define the list of SKUs to scrape
skus = ["RM202-A", "RM202-P", "RM212-A", "RM212-P", "RM252-A", "RM252-P", "20346", "20349", "JBSPTBOXLC", "JBSATBOXLC", "JBSAT500"]

# Base URL for Standard Plumbing Supply 
base_url = "https://www.standardplumbing.com/"

# Function to scrape inventory data by SKU

def scrape_inventory(sku):
    response = requests.get(f"{base_url}inventory/{sku}")
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')
        # Example parsing logic, adjust according to actual HTML structure
        stock_data = {}
        for branch in soup.find_all('div', class_='branch-location'):
            location = branch.find('h3').text.strip()
            inventory_level = branch.find('span', class_='inventory-level').text.strip()
            stock_data[location] = inventory_level
        return stock_data
    else:
        print(f"Failed to fetch data for SKU: {sku}")
        return None

# Main function to gather inventory for all SKUs

def main():
    all_inventory = {}
    for sku in skus:
        inventory = scrape_inventory(sku)
        if inventory:
            all_inventory[sku] = inventory
    # Print or process the inventory data as needed
    print(all_inventory)

if __name__ == '__main__':
    main()
