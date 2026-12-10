# Current increment

## Objective

Deliver requirement 006, Federation navigation, on release/0.2 at website version 0.2a1.

## Scope

Shared primary menu (Home, Find a Club, Events, The Federation, Safeguarding) for all public pages and PHP workflow screens; The Federation group with About Us, News, Photo Albums, International Teams, Rules, Resources & Documents and Useful Links; new Rules, Safeguarding and Useful Links pages; Contact Us footer column; existing routes and legacy redirects retained. Approved Rules and Safeguarding content belongs to requirement 011, and home-page emphasis to 007.

## Acceptance work

- All pages share navigation: `assets/nav.js` renders the menu on 16 public pages and through `page()` in `scripts/portal.php`. Evidence: `tests/test_staging.py` and browser tests over 13 routes plus `/admin/`.
- Keyboard and touch menus work: browser tests cover Enter, Escape, arrow keys, Tab-away, click outside, phone Menu button, tap to expand, tap to follow and 44px touch targets.
- Legacy URLs resolve: `/resources/#rules` redirects to `/rules/` (browser test); `.htaccess` redirects unchanged (static test).
- Rules and Safeguarding remain accessible: fixed menu and footer entries; no visitor preferences exist yet (requirement 009 must keep them unfiltered).

## Verification results

- `pytest -rs` — 15 passed, none skipped (Playwright with installed Chrome; PHP 8.1 built-in server).
- `php tests/testSchedule.php` passed; `php -l scripts/portal.php` clean; `node --check` on `assets/nav.js` and `assets/site.js` clean.
- `runLinter .` and `runLinter --markup` clean.

## Verification still required

- Check the menu on the Apache staging site, including the admin and submission screens with the real database, before setting 006 to Completed.
- Committee review of menu labels and the placeholder Rules and Safeguarding wording.
- Carried forward from the previous increment: verify approved club search/edit, event maintenance, public dd/mm/yyyy dates and calendar grouping by club before release.

## Immediate next action

Deploy release/0.2 to staging, complete the staging check for 006, then implement 007.
