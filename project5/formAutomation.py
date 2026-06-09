from playwright.sync_api import sync_playwright, expect

USERS = [
    {
        'name': 'Alice Smith', 'email': 'alice@test.com',
        'gender': 'Female', 'mobile': '1234567890', 'state': 'NCR', 'city': 'Delhi'
    },
    {
        'name': 'Bob Jones', 'email': 'bob@test.com',
        'gender': 'Male', 'mobile': '9876543210', 'state': 'Uttar Pradesh', 'city': 'Agra'
    },
    {
        'name': 'Charlie Brown', 'email': 'charlie@test.com',
        'gender': 'Male', 'mobile': '8887776665', 'state': 'Haryana', 'city': 'Karnal'
    },
    {
        'name': 'Diana Prince', 'email': 'diana@test.com',
        'gender': 'Female', 'mobile': '7776665554', 'state': 'Rajasthan', 'city': 'Jaipur'
    },
    {
        'name': 'Ethan Hunt', 'email': 'ethan@test.com',
        'gender': 'Male', 'mobile': '6665554443', 'state': 'NCR', 'city': 'Gurgaon'
    }
]

def fill_registration(user: dict):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  
        context = browser.new_context() # Default window size
        page = context.new_page()

        # Increase timeout and handle potential ads
        page.set_default_timeout(60000)
        page.goto('https://demoqa.com/automation-practice-form')

        # Set zoom to 80%
        page.evaluate("document.body.style.zoom = '80%'")

        # Fill Name
        first, *last = user['name'].split()
        page.get_by_placeholder('First Name').fill(first)
        page.wait_for_timeout(1000)
        page.get_by_placeholder('Last Name').fill(' '.join(last) if last else 'Doe')
        page.wait_for_timeout(1000)

        # Fill Email
        page.get_by_placeholder('name@example.com').fill(user['email'])
        page.wait_for_timeout(1000)

        # Select Gender
        page.get_by_text(user['gender'], exact=True).click()
        page.wait_for_timeout(1000)

        # Fill Mobile
        page.get_by_placeholder('Mobile Number').fill(user['mobile'])
        page.wait_for_timeout(1000)

        # State and City selection
        page.locator('#state').scroll_into_view_if_needed()
        page.locator('#state').click()
        page.wait_for_timeout(1000)
        page.get_by_text(user['state'], exact=True).click()
        page.wait_for_timeout(1000)

        page.locator('#city').click()
        page.wait_for_timeout(1000)
        page.get_by_text(user['city'], exact=True).click()
        page.wait_for_timeout(1000)

        # Submit
        page.get_by_role('button', name='Submit').scroll_into_view_if_needed()
        page.get_by_role('button', name='Submit').click()
        page.wait_for_timeout(1000)

        # Success validation
        modal = page.locator('#example-modal-sizes-title-lg')
        expect(modal).to_have_text('Thanks for submitting the form')

        print(f"✅ {user['name']} - form submitted Successfully")

        browser.close()


if __name__ == "__main__":
    for user in USERS:
        fill_registration(user)
