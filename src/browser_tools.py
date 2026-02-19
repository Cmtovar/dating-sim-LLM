"""
Browser Tools - uses sync Playwright to screenshot web pages.
Reuses a single browser + page instance across calls.
"""

import base64
from playwright.sync_api import sync_playwright


class BrowserTools:
    def __init__(self):
        self._playwright = None
        self._browser = None
        self._page = None

    def start(self):
        self._playwright = sync_playwright().start()
        self._browser = self._playwright.chromium.launch(headless=True)
        self._page = self._browser.new_page(viewport={"width": 1280, "height": 800})

    def stop(self):
        if self._browser:
            self._browser.close()
            self._browser = None
        if self._playwright:
            self._playwright.stop()
            self._playwright = None

    def screenshot(self, url: str) -> str:
        """Navigate to url and return a base64-encoded PNG screenshot."""
        self._page.goto(url, wait_until="networkidle")
        png_bytes = self._page.screenshot(full_page=False)
        return base64.standard_b64encode(png_bytes).decode("ascii")

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, *_):
        self.stop()
