#!/usr/bin/env python3
"""Staging build smoke tests using Python's standard library."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class StagingTests(unittest.TestCase):
    def testBuildContainsAllowedFilesOnly(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "staging"
            subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "buildStaging.py"),
                 "--output", str(out)],
                check=True, capture_output=True, text=True,
            )
            routes = [
                "index.html", "find-a-club/index.html",
                "competitions/index.html", "international-teams/index.html",
                "international-teams/over-60s/index.html",
                "international-teams/over-65s/index.html",
                "international-teams/over-70s/index.html",
                "news/index.html", "gallery/index.html", "resources/index.html",
                "about/index.html", "contact/index.html",
                "rules/index.html", "safeguarding/index.html",
                "useful-links/index.html",
            ]
            for route in routes:
                html = (out / route).read_text(encoding="utf-8")
                self.assertIn('id="site-nav"', html, route)
                self.assertIn('assets/nav.js"></script>', html, route)
                # Shared footer: Contact Us column, Rules and Safeguarding always reachable.
                self.assertIn("<h3>Contact Us</h3>", html, route)
                self.assertIn('href="/contact/"', html, route)
                self.assertIn('href="/rules/"', html, route)
                self.assertIn('href="/safeguarding/"', html, route)
                self.assertIn('id="app"', html, route)
                self.assertIn("noindex,nofollow", html, route)
                self.assertIn('href="mailto:info@niwalkingfootball.com"', html, route)
                self.assertIn("Contact us at info@niwalkingfootball.com", html, route)
                self.assertNotIn("Current live website", html, route)
                self.assertNotIn("facebook.com", html, route)
                self.assertNotIn("irishfa.com", html, route)
            self.assertTrue((out / "assets/site.js").is_file())
            self.assertTrue((out / "assets/nav.js").is_file())
            self.assertTrue((out / "assets/site.css").is_file())
            self.assertTrue((out / "version.css").is_file())
            self.assertTrue((out / "player-profiles/index.html").is_file())
            self.assertFalse((out / "data").exists(), "Never deploy raw data archive")
            self.assertFalse((out / "REQUIREMENTS.md").exists())
            self.assertFalse((out / ".github").exists())

    def testRepoRootApacheProtectsArchives(self):
        rules = (ROOT / ".htaccess").read_text(encoding="utf-8")
        for entry in (".git", ".github", "data", "documentation",
                      "project", "scripts", "tests", "output"):
            self.assertIn(entry, rules)
        self.assertIn("Require all denied", rules)
        self.assertIn("Options -Indexes", rules)
        self.assertIn('X-Robots-Tag', rules)
        self.assertIn('FilesMatch', rules)

    def testWebsiteVersion(self):
        import re
        version = (ROOT / "version.css").read_text(encoding="utf-8")
        self.assertRegex(version, r'--siteVersion:\s*"\d+\.\d+(?:\.\d+)?(?:a\d+)?";')
        css = (ROOT / "assets/site.css").read_text(encoding="utf-8")
        self.assertIn('@import url("/version.css");', css)
        self.assertIn('content:"Website version " var(--siteVersion)', css)
        self.assertIn(".footer-bottom::after", css)
        self.assertIn(".portal-version::after", css)
        self.assertIn('class="portal-version"', (ROOT / "scripts/portal.php").read_text(encoding="utf-8"))

    def testArchiveAndLinks(self):
        js = (ROOT / "assets/site.js").read_text(encoding="utf-8")
        self.assertIn("length:5", js)
        self.assertIn('concat("older")', js)
        self.assertIn("Calendar of forthcoming events", js)
        self.assertIn("Past Events", js)
        self.assertIn("602931127880903", js)
        self.assertIn("info@niwalkingfootball.com", js)
        self.assertNotIn("EMAIL_ACTIVE", js)
        # External federation links appear only on the Useful Links page.
        links = js.split("function usefulLinks(){", 1)[1].split("function safeguarding(){", 1)[0]
        self.assertIn("Useful Links", links)
        self.assertIn("LINKS.ifa", links)
        self.assertIn("LINKS.walking", links)
        self.assertIn("LINKS.facebook", links)
        self.assertNotIn("LINKS.facebook", js.replace(links, ""))
        self.assertNotIn("LINKS.ifa", js.replace(links, ""))
        self.assertNotIn("LINKS.walking", js.replace(links, ""))
        self.assertIn('href="mailto:info@niwalkingfootball.com"', (ROOT / "scripts/portal.php").read_text(encoding="utf-8"))
        self.assertIn('role="tab"', js)
        self.assertTrue((ROOT / "gallery/index.html").is_file())

    def testNavigationAndTeamRoutesInScript(self):
        js = (ROOT / "assets/site.js").read_text(encoding="utf-8")
        for path in ("/find-a-club/", "/competitions/", "/international-teams/",
                     "/news/", "/resources/", "/about/", "/contact/",
                     "/rules/", "/safeguarding/", "over-60s", "over-65s", "over-70s"):
            self.assertIn(path, js)
        for route in ('"/rules"?rules()', '"/useful-links"?usefulLinks()',
                      '"/safeguarding"?safeguarding()'):
            self.assertIn(route, js)
        # The old Rules panel anchor still resolves.
        self.assertIn('path==="/resources"&&window.location.hash==="#rules"', js)
        self.assertIn('club-query', js)
        self.assertIn("historical", js.lower())

    def testNavigationStructure(self):
        import re
        nav = (ROOT / "assets/nav.js").read_text(encoding="utf-8")
        labels = re.findall(r'label:"([^"]+)"', nav)
        self.assertEqual(labels, [
            "Home", "Find a Club", "Events", "The Federation",
            "About Us", "News", "Photo Albums", "International Teams", "Rules",
            "Resources & Documents", "Useful Links", "Safeguarding",
        ])
        # Contact moves to the footer; it is not a menu entry.
        self.assertNotIn("/contact/", nav)
        self.assertIn("aria-expanded", nav)
        self.assertIn("Escape", nav)
        self.assertNotIn("NAV", (ROOT / "assets/site.js").read_text(encoding="utf-8"))

    def testWorkflowScreensShareNavigation(self):
        portal = (ROOT / "scripts/portal.php").read_text(encoding="utf-8")
        self.assertIn("/assets/nav.js", portal)
        self.assertIn('id="site-nav"', portal)
        self.assertIn('id="nav-toggle"', portal)

    def testLegacyRedirectsRetained(self):
        import re
        rules = (ROOT / ".htaccess").read_text(encoding="utf-8")
        for legacy, target in (("player-profiles", "/international-teams/"),
                               ("latest-news", "/news/"),
                               ("affiliated-clubs", "/find-a-club/")):
            self.assertRegex(rules, r"\^" + legacy + r"/\?\$ " + re.escape(target))


if __name__ == "__main__":
    unittest.main()
