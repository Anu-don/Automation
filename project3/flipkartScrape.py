import csv
from playwright.sync_api import sync_playwright 
from time import sleep
from datetime import datetime

def flipkartScrapper(url, file="Flipkart", pages=1):
    """
    Scrapes Flipkart search results.
    :param url: The Flipkart search URL.
    :param file: Prefix for the output CSV and screenshot.
    :param pages: Number of pages to scrape (default 1).
    """
    with sync_playwright() as p:
        # Headless mode as requested
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        all_products = []
        
        try:
            print(f"Opening URL: {url}")
            page.goto(url, wait_until="domcontentloaded", timeout=60000)

            # Close login popup if it appears
            try:
                # Common Flipkart login popup close buttons
                page.wait_for_selector('span._30XB9F, button._2KpZ6l._2doB4z', timeout=5000)
                page.locator('span._30XB9F, button._2KpZ6l._2doB4z').first.click()
                print("Closed login popup.")
            except:
                pass

            page_count = 1
            while (page_count <= pages):
                print(f"Scraping page {page_count}...")
                
                # Wait for product containers to load
                try:
                    page.wait_for_selector('div[data-id]', timeout=15000)
                except:
                    print("Timeout waiting for product cards. Ending.")
                    break

                # Scroll to load all lazy-loaded elements
                page.evaluate("window.scrollTo(0, document.body.scrollHeight/2)")
                sleep(1)
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                sleep(1)

                # Find all product containers
                cards = page.locator('div[data-id]').all()
                print(f"Found {len(cards)} products on page {page_count}")

                for card in cards:
                    # Title selectors (Updated based on common patterns)
                    title = "N/A"
                    title_selectors = [
                        'div.KzDlHZ', 'a.wubC78', 'div._4rR01T', 
                        'a.IRpwS_', 'div._3wU53n', 'div.Y7YV6G',
                        'div.hGSR34', 'a[title]'
                    ]
                    for s in title_selectors:
                        t_el = card.locator(s)
                        if t_el.count() > 0:
                            if s == 'a[title]':
                                title = t_el.first.get_attribute('title')
                            else:
                                title = t_el.first.text_content().strip()
                            if title: break
                    
                    # If still N/A, try to find the first likely link
                    if title == "N/A" or not title:
                        potential_titles = card.locator('a').all()
                        for p_t in potential_titles:
                            text = p_t.text_content().strip()
                            if len(text) > 10: # Likely a title
                                title = text
                                break

                    # Price selectors
                    price = "N/A"
                    price_selectors = ['div.Nx9bqj', 'div._30jeq3', 'div._1vC4OE', 'div.hZ3P6w']
                    for s in price_selectors:
                        p_el = card.locator(s)
                        if p_el.count() > 0:
                            price = p_el.first.text_content().strip()
                            break
                    
                    # Rating selectors
                    rating = "N/A"
                    rating_selectors = ['div.XQD_Y9', 'div._3LWZlK', 'span._2_m_AL', 'div.MKiFS6']
                    for s in rating_selectors:
                        r_el = card.locator(s)
                        if r_el.count() > 0:
                            rating = r_el.first.text_content().strip()
                            break
                    
                    if title != "N/A":
                        all_products.append({
                            'title': title, 
                            'price': price, 
                            'rating': rating
                        })
                
                # Check for next page if we haven't reached the limit
                if page_count < pages:
                    next_btn = page.locator('a:has-text("Next"), span:has-text("Next")').last
                    if next_btn.count() > 0 and next_btn.is_visible():
                        print(f"Navigating to page {page_count + 1}...")
                        next_btn.click()
                        # Wait for page transition
                        page.wait_for_load_state('load')
                        sleep(3)
                        page_count += 1
                    else:
                        print("No 'Next' button found. Ending scrape.")
                        break
                else:
                    break

        except Exception as e:
            print(f"An error occurred: {e}")

        # Save data
        date_str = datetime.now().strftime("%d_%m_%Y")
        file_name = f"{file}_{date_str}"
        output_dir = "outputFile"
        
        # Ensure directory exists
        import os
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        file_path = os.path.join(output_dir, file_name)
        
        if all_products:
            with open(file_path + ".csv", 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=['title', 'price', 'rating'])
                writer.writeheader()
                writer.writerows(all_products)
            print(f'Successfully scraped {len(all_products)} products -> {file_path}.csv')
        else:
            print("No products scraped. Check if selectors are still valid.")

        # Capture a final screenshot for verification
        try:
            page.screenshot(path=f"{file_path}.png", full_page=True)
            print(f"Screenshot saved as {file_path}.png")
        except Exception as screenshot_error:
            print(f"Could not save screenshot: {screenshot_error}")
            
        browser.close()

if __name__ == "__main__":

    obj = input("Enter object to be Search: ")
    # URL for laptops search
    url = "https://www.flipkart.com/search?q="+obj
    # File name prefix
    file_prefix = "FlipkartScrapper"+obj
    
    # Scrape n pages (1 is default)
    flipkartScrapper(url, file_prefix, pages=1)
