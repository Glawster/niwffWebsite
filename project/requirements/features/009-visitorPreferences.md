# 009: Visitor preferences

## Status

ToDo

## Outcome

Let visitors manage their website experience without an account.

## Context

Committee meeting 2026-12-10 and subsequent website design discussion.

## Scope

- Header My Preferences, default all, women includes mixed, men only men per request, explicit mixed option; eligible age vs exact group, social/competitive, reset and active indicator; browser-local storage, no personal identity or analytics; safe fallback if storage unavailable.

## Out of scope

- Unrelated features; production deployment without acceptance and committee approval.

## Acceptance criteria

1. Selection persists across reload/navigation on same browser; women sees women/mixed, men sees men only, 70+ exact excludes 50+ and unrestricted; eligible mode respects min/max; reset restores all; unknown data is labelled rather than asserted eligible.

## Dependencies and decisions

- 008; ADR-001; mixed default for men remains as requested pending any later change.

## Verification

- Test normal, boundary and failure cases; exercise real PHP/MySQL/public browser paths where relevant. Record evidence in currentIncrement; run relevant existing regression tests and markup checks.

## Change history

- 2026-12-10: created — committee feedback and follow-up design.
