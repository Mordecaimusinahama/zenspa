import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        pages = [
            ('', 'home.png'),
            ('features/', 'features.png'),
            ('learn/', 'learn.png'),
            ('explore/', 'explore.png'),
            ('about/', 'about.png'),
            ('contact/', 'contact.png'),
        ]

        for path, filename in pages:
            await page.goto(f'http://127.0.0.1:8001/{path}')
            await page.screenshot(path=f'/home/jules/verification/{filename}', full_page=True)
            print(f'Captured {filename}')

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
