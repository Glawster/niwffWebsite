# 006: Federation navigation

## Status

InProgress

## Outcome

Find information through a simpler top-level menu.

## Context

Committee meeting 2026-12-10 and subsequent website design discussion.

## Scope

- Home, Find a Club, Events, The Federation, Safeguarding; Federation children About Us, News, Photo Albums, International Teams, Rules, Resources & Documents, Useful Links; remove standalone Resources and International Teams menu entries, retain existing routes or redirects; footer Contact Us.

## Out of scope

- Unrelated features; production deployment without acceptance and committee approval.

## Acceptance criteria

1. All pages share navigation; keyboard/touch menus work; legacy URLs resolve; Rules and Safeguarding remain accessible regardless of preferences.

## Dependencies and decisions

- 003; 011; 007.

## Verification

- Test normal, boundary and failure cases; exercise real PHP/MySQL/public browser paths where relevant. Record evidence in currentIncrement; run relevant existing regression tests and markup checks.

## Change history

- 2026-12-10: created — committee feedback and follow-up design.
- 2026-12-10: InProgress — shared navigation implemented on release/0.2; staging browser check outstanding.
