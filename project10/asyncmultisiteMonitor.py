import asyncio 
import time
from dataclasses import dataclass
from playwright.async_api import async_playwright, Browser

@dataclass
class MonitorResults:
    url: str
    status: str = 'OK'
    load_time_ms: float = 0.0
    keyword_found: bool = True
    error: str = ''

SITES = [
    {'url': 'https://playwright.dev', 'keyword': 'Playwright'},
    {'url': 'https://python.org', 'keyword': 'Python'},
    {'url': 'https://github.com', 'keyword': "GitHub"},
    {'url': 'https://docs.python.org/3/', 'keyword': 'Documentation'}
]

SLOW_THRESHOLD_MS = 5000
async def check_site(browser: Browser, cfg: dict) -> MonitorResults:
    result = MonitorResults(url=cfg['url'])
    try:
        context = await browser.new_context()
        page = await context.new_page()

        t0 = time.monotonic()
        await page.goto(cfg['url'], wait_until='domcontentloaded',  timeout=15_000)
        result.load_time_ms = (time.monotonic() - t0) * 1000

        content = await page.content()
        result.keyword_found = cfg['keyword'].lower() in content.lower()

        if result.load_time_ms > SLOW_THRESHOLD_MS:
            result.status = 'SLOW'
        elif not result.keyword_found:
            result.status = 'MISSING_KEYWORD'

        await context.close()

    except Exception as exc:
        result.status = 'ERROR'
        result.error = str(exc)

    return result

async def monitor_loop(interval_sec=60, rounds=3):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)

        for round_num in range(1, rounds + 1):
            print(f'\n ======> Round {round_num} <======')
            tasks = [check_site(browser, cfg) for cfg in SITES]
            results = await asyncio.gather(*tasks)

            for r in results:
                icon = '✅' if r.status == 'OK' else '🚨'
                print(f'{icon} {r.url:<45} {r.load_time_ms:>7.0f} ms [{r.status}]')

                if r.error:
                    print(f'    ↳ Error: {r.error}')

            if round_num < rounds:
                print(f'sleeping {interval_sec}s before next check...')
                await asyncio.sleep(interval_sec)

        await browser.close()

if __name__ == "__main__" :
    asyncio.run(monitor_loop(interval_sec=30, rounds=3))