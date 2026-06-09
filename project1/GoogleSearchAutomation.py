from playwright.sync_api import sync_playwright 
import time
from datetime import datetime

################################
####### slow writing ###########
################################
def slow_writing(element, text, delay = 1):
    for char in text:
        element.fill(char)
        time.sleep(delay)

def google_search(query):

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        con = browser.new_context()
        page = con.new_page()
        page.goto("https://www.google.com/")

        for btn in ["Accept all", "Reject all", "No thanks", "Do not use Chrome"]:
            try:
                page.get_by_role("button", name=btn).click(timeout=2000)
            except:
                pass

        search_box = page.locator("[name='q']")
        search_box.wait_for(state="visible", timeout=400000)
        # slow_writing(search_box, query)
        search_box.press_sequentially(query, delay=250)
        search_box.press("Enter")

        page.pause()  # Pause to allow manual inspection if needed
        input("Press Enter to continue...")  # Wait for user input before proceeding

        page.wait_for_load_state('networkidle')
        print('Page Title:', page.title())

        results = page.locator('h3').all_text_contents()

        for i, r in enumerate(results, start=1):
            print(f"{i}. {r}")

        dt = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        page.screenshot(path=f"google_search_results{dt}.png", full_page=True)
        print(f'Screenshot saved as google_search_results{dt}.png')
        
        browser.close()


if __name__ == "__main__":
    google_search(input("Enter your search query: "))