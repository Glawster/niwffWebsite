# 010: Personalised club and content views

## Status

ToDo

## Outcome

Show matching sessions and relevant public information consistently.

## Context

Committee meeting 2026-12-10 and subsequent website design discussion.

## Scope

- Club cards and detail pages show matching sessions, hide clubs without confirmed matches in strict filters, offer show all and clear empty states; keep general contact/safeguarding; apply shared classifications to news, events, photo albums and teams in later slice; general announcements and essential pages never hidden.

## Out of scope

- Unrelated features; production deployment without acceptance and committee approval.

## Acceptance criteria

1. Same criteria give same results across card/detail; all-mode restores every approved session including unknown; no-match state offers reset; unclassified content clearly labelled; general and safety content stays available.

## Dependencies and decisions

- 008, 009, 002, 003; ADR-001.

## Verification

- Test normal, boundary and failure cases; exercise real PHP/MySQL/public browser paths where relevant. Record evidence in currentIncrement; run relevant existing regression tests and markup checks.

## Change history

- 2026-12-10: created — committee feedback and follow-up design.
