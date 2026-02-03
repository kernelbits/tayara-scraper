from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import requests
import os 

os.makedirs('images', exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    
    count = 0
    downloaded = set()
    
    for page_num in range(1, 4):  
        url = f"https://www.tayara.tn/listing/c/v%C3%A9hicules/?page={page_num}"
        print(f"\n Scraping page {page_num}...")
        
        page.goto(url)
        page.wait_for_timeout(3000)

        html = page.content()
        soup = BeautifulSoup(html, 'html.parser')

        images = soup.find_all('img')
        
        for img in images:
            src = img.get('src') or img.get('data-src')
            
            if not src:
                continue
            
            if 'mediaGateway' not in src:
                continue
            
            if src in downloaded:
                continue
            downloaded.add(src)
            
            count += 1
            try:
                response = requests.get(src, timeout=10)
                filepath = f"images/tayara_{count}.jpg"
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                print(f"✅ {count}: {filepath}")
                
            except Exception as e:
                print(f"❌ Failed: {e}")

    browser.close()
    print(f"\n Done Downloaded {count} images total")