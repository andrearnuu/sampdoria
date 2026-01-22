from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        # Use absolute path for file://
        path = os.path.abspath("index.html")
        page.goto(f"file://{path}")

        # Wait for fonts and animations to settle
        page.wait_for_timeout(2000)

        # Screenshot Hero (White/Navy/Gold)
        page.set_viewport_size({"width": 1920, "height": 1080})
        page.screenshot(path="verification/hero_final.png")

        # Scroll to About (Navy Section)
        page.locator("#about").scroll_into_view_if_needed()
        page.wait_for_timeout(1000)
        page.screenshot(path="verification/about_final.png")

        # Scroll to Services
        page.locator("#services").scroll_into_view_if_needed()
        page.wait_for_timeout(1000)
        page.screenshot(path="verification/services_final.png")

        browser.close()

if __name__ == "__main__":
    run()
