from playwright.sync_api import sync_playwright, Route, Request
import json

MOCK_WEATHER = {
    'city': 'Testville',
    'temperature': 22,
    'condition': 'Sunny',
    'humidity': 45
}

def handle_route(route: Route, request: Request):
    url = request.url

    blocked = ['doubleclick.net', 'google-analytics.com', 'facebook.com/tr']
    if any(b in url for b in blocked):
        route.abort()
        return 
    
    if '/api/weather' in url:
        route.fulfill(
            status=200,
            content_type='application/json',
            body=json.dumps(MOCK_WEATHER)
        )

        return 
    
    route.continue_()


def demo_interceptor():
    with sync_playwright()as p:
        browser = p.chromium.launch(headless = False, args=['--window-size=960,640'])
        context = browser.new_context(viewport={
            'height':640,
            'width':960
        })

        page = context.new_page()

        page.route('**/*', handle_route)

        requests_log = []
        page.on('request', lambda req: requests_log.append(req.url))
        page.on('response', lambda res: print(f' {res.status} {res.url[:80]}'))

        page.goto('https://playwright.dev')
        page.wait_for_load_state('networkidle')

        print(f'\nTotal requents captured: {len(requests_log)}')

        browser.close()



if __name__ == "__main__":
    demo_interceptor()
