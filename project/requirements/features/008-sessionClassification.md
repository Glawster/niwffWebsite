# 008: Club session classification

## Status

ToDo

## Outcome

Capture accurate eligibility and playing opportunities per session.

## Context

Committee meeting 2026-12-10 and subsequent website design discussion.

## Scope

- Repeatable sessions with men's, women's, mixed or unknown category; minimum/optional maximum age or explicitly unrestricted; social/competitive/both/unknown, venue/day/start/end, optional session contact/accessibility/cost; preserve legacy data and approval/audit; no invented classification.

## Out of scope

- Unrelated features; production deployment without acceptance and committee approval.

## Acceptance criteria

1. Registration, amendment, maintenance and approved public API round-trip multiple sessions; invalid ranges rejected; legacy unknown remains unknown; private data never leaks.

## Dependencies and decisions

- 004, 005; ADR-001.

## Verification

- Test normal, boundary and failure cases; exercise real PHP/MySQL/public browser paths where relevant. Record evidence in currentIncrement; run relevant existing regression tests and markup checks.

## Change history

- 2026-12-10: created — committee feedback and follow-up design.
