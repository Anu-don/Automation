from playwright.sync_api import sync_playwright

LOCATIONS = {
    'Mumbai': {'latitude': 19.0760, 'longitude': 72.8777},
    'London': {'latitude': 52.5074, 'longitude': -0.1278},
    'New York': {'latitude': 40.7128, 'longitude': -74.0060},
    'Tokyo': {'latitude': 35.6762, 'longitude': 139.6503}
}

def test_location_aware_site(city: str):
    coords = LOCATIONS[city]

    with sync_playwright() as p:
        iphone = p.devices['iPhone 14']

        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            **iphone,
            locale='en-US',
            timezone_id='Asia/Kolkata',
            geolocation=coords,
            permissions=['geolocation'],
        )

        page = context.new_page()
        print(f'Emulating {city} @ {coords}')
        print(f'Viewport: {page.viewport_size}')

        page.goto('https://www.timeanddate.com/worldclock/', wait_until='domcontentloaded')
        # page.wait_for_load_state('networkidle')

        page.screenshot(path=f'mobile_{city.lower()}.png', full_page=True)
        print(f'Screenshot saved: mobile_{city.lower()}.png')

        context.set_geolocation({'latitude': coords['latitude'] + 0.01,
                                'longitude': coords['longitude'] + 0.01})
    
        print('Geolocation updates')

        browser.close()

if __name__ == "__main__":
    for city in LOCATIONS:
        test_location_aware_site(city)