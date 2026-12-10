#!/usr/bin/env python3
"""Browser acceptance tests for the shared navigation (requirement 006).

Serves the repository with PHP's built-in server and drives a real browser
with Playwright. Skips with a reason when PHP, Playwright or a browser is
unavailable; release validation runs in the project environment where all
three are present.
"""
from __future__ import annotations

import shutil
import socket
import subprocess
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

try:
    from playwright.sync_api import sync_playwright
except ImportError:  # optional development dependency
    sync_playwright = None

PUBLIC_ROUTES = [
    "/", "/find-a-club/", "/competitions/", "/about/", "/news/", "/gallery/",
    "/international-teams/", "/international-teams/over-60s/", "/rules/",
    "/resources/", "/useful-links/", "/safeguarding/", "/contact/",
]
FEDERATION_LINKS = [
    "About Us", "News", "Photo Albums", "International Teams", "Rules",
    "Resources & Documents", "Useful Links",
]


def _freePort() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def _browserLaunch(playwright):
    # Prefer Playwright's bundled Chromium; fall back to an installed Chrome.
    try:
        return playwright.chromium.launch()
    except Exception:
        return playwright.chromium.launch(channel="chrome")


@unittest.skipIf(sync_playwright is None, "playwright is not installed")
@unittest.skipIf(shutil.which("php") is None, "php is not installed")
class NavigationBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        port = _freePort()
        cls.base = f"http://127.0.0.1:{port}"
        cls.server = subprocess.Popen(
            ["php", "-S", f"127.0.0.1:{port}", "-t", str(ROOT)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        # Wait for the server to accept connections.
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", port), timeout=0.1).close()
                break
            except OSError:
                time.sleep(0.1)
        cls.playwright = sync_playwright().start()
        try:
            cls.browser = _browserLaunch(cls.playwright)
        except Exception as error:
            cls.playwright.stop()
            cls.server.terminate()
            raise unittest.SkipTest(f"no Playwright browser available: {error}")

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()
        cls.server.terminate()
        cls.server.wait(timeout=5)

    def _page(self, path: str, **context):
        ctx = self.browser.new_context(**context)
        self.addCleanup(ctx.close)
        page = ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(self.base + path)
        page.wait_for_selector("#site-nav a", state="attached")
        self.addCleanup(lambda: self.assertEqual(errors, [], path))
        return page

    def testEveryPageSharesNavigation(self):
        for path in PUBLIC_ROUTES:
            page = self._page(path)
            top = page.locator("#site-nav > a, #site-nav > .nav-group > button")
            self.assertEqual(
                top.all_inner_texts(),
                ["Home", "Find a Club", "Events", "The Federation ▾", "Safeguarding"],
                path,
            )
            self.assertEqual(page.locator("#nav-federation a").all_text_contents(),
                             FEDERATION_LINKS, path)
            self.assertEqual(page.locator(".footer h3", has_text="Contact Us").count(), 1, path)
            self.assertNotIn("Loading", page.locator("main").inner_text(), path)

    def testCurrentPageMarked(self):
        page = self._page("/international-teams/over-70s/")
        self.assertEqual(page.locator('[aria-current="page"]').inner_text(), "International Teams")
        self.assertEqual(page.locator(".nav-group.is-current").count(), 1)
        page = self._page("/safeguarding/")
        self.assertEqual(page.locator('#site-nav > a[aria-current="page"]').inner_text(), "Safeguarding")

    def testKeyboardOperatesFederationMenu(self):
        page = self._page("/", viewport={"width": 1280, "height": 900})
        button = page.locator(".nav-group-toggle")
        submenu = page.locator("#nav-federation")
        button.focus()
        page.keyboard.press("Enter")
        self.assertEqual(button.get_attribute("aria-expanded"), "true")
        self.assertTrue(submenu.is_visible())
        page.keyboard.press("Escape")
        self.assertEqual(button.get_attribute("aria-expanded"), "false")
        self.assertTrue(submenu.is_hidden())
        self.assertTrue(button.evaluate("el => el === document.activeElement"))
        # ArrowDown opens the group and focuses its first link; arrows move within it.
        page.keyboard.press("ArrowDown")
        self.assertEqual(page.evaluate("document.activeElement.textContent"), "About Us")
        page.keyboard.press("ArrowUp")
        self.assertEqual(page.evaluate("document.activeElement.textContent"), "Useful Links")
        # Tabbing past the last link closes the group.
        page.keyboard.press("Tab")
        self.assertTrue(submenu.is_hidden())
        self.assertEqual(page.evaluate("document.activeElement.textContent"), "Safeguarding")
        # Enter on a link follows it.
        button.focus()
        page.keyboard.press("ArrowDown")
        page.keyboard.press("ArrowUp")
        page.keyboard.press("ArrowUp")
        page.keyboard.press("ArrowUp")
        with page.expect_navigation():
            page.keyboard.press("Enter")
        self.assertTrue(page.url.endswith("/rules/"))

    def testClickOutsideClosesMenu(self):
        page = self._page("/", viewport={"width": 1280, "height": 900})
        page.locator(".nav-group-toggle").click()
        self.assertTrue(page.locator("#nav-federation").is_visible())
        page.locator("main").click(position={"x": 5, "y": 5})
        self.assertTrue(page.locator("#nav-federation").is_hidden())

    def testTouchMenuOnPhone(self):
        page = self._page("/", viewport={"width": 390, "height": 844},
                          has_touch=True, is_mobile=True)
        nav = page.locator("#site-nav")
        self.assertTrue(nav.is_hidden())
        page.locator("#nav-toggle").tap()
        self.assertTrue(nav.is_visible())
        self.assertEqual(page.locator("#nav-toggle").get_attribute("aria-expanded"), "true")
        page.locator(".nav-group-toggle").tap()
        rules = page.locator("#nav-federation a", has_text="Rules")
        self.assertTrue(rules.is_visible())
        # Touch targets are at least 44px tall.
        for target in (page.locator(".nav-group-toggle"), rules,
                       page.locator("#site-nav > a", has_text="Safeguarding")):
            self.assertGreaterEqual(target.bounding_box()["height"], 44)
        with page.expect_navigation():
            rules.tap()
        self.assertTrue(page.url.endswith("/rules/"))

    def testLegacyRulesAnchorRedirects(self):
        page = self._page("/resources/#rules")
        page.wait_for_url("**/rules/")
        self.assertEqual(page.locator("h1").inner_text(), "Rules")

    def testWorkflowScreenSharesNavigation(self):
        # Without a database the workflow returns its error page, which still
        # uses the shared header.
        page = self._page("/admin/")
        self.assertEqual(page.locator("#nav-federation a").all_text_contents(), FEDERATION_LINKS)
        self.assertEqual(page.locator("#site-nav > a", has_text="Safeguarding").count(), 1)


if __name__ == "__main__":
    unittest.main()
