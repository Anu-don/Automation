from playwright.sync_api import sync_playwright 
from time import sleep 
from pathlib import Path 

URLS = [
    'https://playwright.dev',
    'https://python.org',
    'https://doc.python.org/3/',
    'https://www.razer.com/pc/gaming-laptops'
]

def slow_print(*args, delay=0.02, end='\n', sep=' '):
    text = sep.join(map(str, args))
    for char in text:
        print(char, end='', flush=True)
        sleep(delay)
    print(end=end, flush=True)

def export_page(urls: list, out_dir='exports'):
    Path(out_dir).mkdir(exist_ok=True)

    with sync_playwright() as p:
        brow = p.chromium.launch(headless=False)
        cont = brow.new_context(
            viewport={
                'width': 1920, 'height': 1080
            }
        )
        
        for i, url in enumerate(urls, 1):
            page = cont.new_page()
            page.goto(url, wait_until='load',timeout=90000)
            
            slug = url.replace('https://','').replace('/','_').strip('_')

            png_path = f'{out_dir}/{slug}.png'
            page.screenshot(path = png_path, full_page = True)
            slow_print(f'[{i}] PNG -> {png_path}')

            pdf_path = f'{out_dir}/{slug}.pdf'
            page.pdf(
                path=pdf_path,
                format='A4',
                print_background=True,
                margin={
                    'top':'1cm', 'bottom':'1cm',
                    'left':'1cm', 'right':'1cm'
                }
            )
            
            slow_print(f'[{i}] PDF -> {pdf_path}')
            page.close()

        brow.close()

if __name__ == "__main__":
    # export_page(URLS) 

    slow_print("Enter Number of link u Want to try: ", end='')
    raw_n = input().strip()
    # Strip BOM or other non-numeric chars if present
    import re
    n_match = re.search(r'\d+', raw_n)
    if not n_match:
        slow_print("Invalid number of links.")
        exit(1)
    n = int(n_match.group())
    urls = []
    slow_print("\n")
    for i in range(n):
        url = input("Enter link to create pdf: ")
        if url in ['na','not','stop','quite','thanku']:
            slow_print("\t\t > Welcome Master : )   ")
            break
        urls.append(url)

    slow_print("\nYour Inputs are:")
    for i in urls:
        slow_print(">> ",i)
    

    input("\n\nEnter to continue ...")

    export_page(urls)


