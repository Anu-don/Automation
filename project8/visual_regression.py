import pytest
from playwright.sync_api import Page, expect


@pytest.mark.parametrize('theme', ['light', ' dark'])
def test_homepage_visual(page: Page, theme: str):
    page.goto(f'https://playwright.dev?theme={theme}')
    page.wait_for_load_state('networkidle')

    page.wait_for_timeout(500)

    expect(page).to_have_screenshot(
        f'homepage-{theme}.png',
        full_page=True,
        threshold=0.1,
        max_diff_pixels=200
    )

def test_nav_component(page: Page):
    page.goto('https://playwright.dev')

    nav = page.locator('nav.navbar')
    expect(nav).to_have_screenshot(
        'navbar.png',
        clip={'x': 0,'y': 0, 'width': 1280,'height': 80}
    )

def test_button_states(page: Page):
    page.goto('https://playwright.dev')
    btn = page.get_by_role('link', name='Get started')

    expect(btn).to_have_screenshot('btn-default.png')

    btn.hover()
    expect(btn).to_have_screenshot('btn-hover.png')