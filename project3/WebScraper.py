import csv
import os
from playwright.sync_api import sync_playwright
from time import sleep
from datetime import datetime


def scrape_products(url, output_file_prefix):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless = False)
        context = browser.new_context()
        page = context.new_page()
        all_products = []

        page.goto(url)
        sleep(5)

        while True:
            page.wait_for_selector('article.product_pod')
            cards = page.locator('article.product_pod').all()

            for card in cards:
                title = card.locator('h3 a').get_attribute('title')
                price = card.locator('.price_color').inner_text().strip()
                rating_element = card.locator('.star-rating')
                rating = rating_element.get_attribute('class').replace('star-rating', '').strip() if rating_element.count() > 0 else "N/A"

                all_products.append({'title': title, 'price': price, 'rating': rating})

            next_btn = page.locator('li.next a')
            if next_btn.count() == 0:
                break

            next_btn.click()
            page.wait_for_load_state('networkidle')

        # Setup output directory
        output_dir = "outputFile"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        file_path = os.path.join(output_dir, output_file_prefix)

        with open(file_path + ".csv", 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=['title', 'price', 'rating'])
            writer.writeheader()
            writer.writerows(all_products)

        print(f'Scraped {len(all_products)} products -> {file_path}.csv')
        page.screenshot(path = f"{file_path}.png", full_page=True)
        browser.close()


if __name__ == "__main__":
    # url = input("Enter Url for product scraping: ")
    # csvfile = input("Enter CSV file Name: ")
    url = "https://books.toscrape.com/"
    csvfile_prefix = "BookTOScrape"
    scrape_products(url, csvfile_prefix)