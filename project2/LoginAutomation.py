from playwright.sync_api import sync_playwright, expect
from time import sleep

##############################
###### slow Writing #########
##############################
def slow_typing(element, text, delay=100):
    element.press_sequentially(text, delay=delay)
    sleep(.5)


def login_to_website(url, username, password):
    with sync_playwright() as p:
        brow = p.chromium.launch(headless=False)
        context = brow.new_context()
        page=context.new_page()

        page.goto(url)  # Navigate to login page 

        uname = page.get_by_label("Username")
        upwd = page.get_by_label("Password")

        slow_typing(uname, username)
        slow_typing(upwd, password)

        page.get_by_role("button", name='Submit').click() # Click the Submit Button :)
        
        page.wait_for_url("**/logged-in-successfully/", timeout=10000) # Wait for the Dashboard to load

        success_msg = page.get_by_text("Logged In Successfully")
        expect(success_msg).to_be_visible()

        print('Login successful!')

        cookies = page.context.cookies()
        print(f'Session has {len(cookies)} cookies:')

        page.screenshot(path='Screenshot.png')
        brow.close()

if __name__ == "__main__":
    url = "https://practicetestautomation.com/practice-test-login/?utm_source=chatgpt.com"
    username = 'student'
    password = 'Password123'
    login_to_website(url, username, password)