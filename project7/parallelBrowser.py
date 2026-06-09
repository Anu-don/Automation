import pytest 
import re
import os
from playwright.sync_api import Page, expect

# List of URLs to check
URLS = [
    'https://playwright.dev',
    'https://github.com',
    'https://www.google.com',
    'https://www.wikipedia.org',
    'https://python.org'
]

# Ensure screenshots directory exists
if not os.path.exists('screenshots'):
    os.makedirs('screenshots')

# Hook to capture test result for the screenshot fixture
# This is required for the 'capture_on_fail' fixture to know if the test failed
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

@pytest.fixture(scope='function', autouse=True)
def capture_on_fail(page: Page, request):
    yield
    # Check if the test failed during the 'call' phase
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        test_name = request.node.name.replace(' ', '_')
        # Remove invalid characters for filenames
        test_name = re.sub(r'[^\w\-_\. ]', '_', test_name)
        page.screenshot(path=f'screenshots/{test_name}.png')

# Fixture to force headless = False so you can see the windows
@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "headless": False,
        "slow_mo": 500, # Added slow motion so actions are easier to follow
    }

class TestWebsites:
    @pytest.mark.parametrize("url", URLS)
    def test_check_website(self, page: Page, url: str):
        """Tests that each website in the list can be loaded and has a title."""
        page.goto(url)
        # Simple check: page should have a non-empty title
        expect(page).not_to_have_title("")
        print(f"Successfully visited {url} and title is: {page.title()}")

    def test_playwright_get_started(self, page: Page):
        """Specific test for Playwright 'Get Started' link."""
        page.goto('https://playwright.dev')
        page.get_by_role('link', name='get started').click()
        expect(page).to_have_url(re.compile('.*/docs/intro'))

    def test_playwright_search(self, page: Page):
        """Specific test for Playwright search functionality."""
        page.goto("https://playwright.dev")
        page.keyboard.press('Control+K')
        search_box = page.get_by_placeholder('Search docs')
        expect(search_box).to_be_focused()
