# 001: Event submission and publication

## Status

ToDo

## Outcome

Provide club event submissions and controlled publication.

## Context

Migrated from the pre-existing root requirements; implementation status requires verification.

## Scope

- Preserve event fields, pending approval, calendar, historical movement and copy-ready Facebook event information; do not automate Facebook without permissions.

## Out of scope

- Unrelated features; production deployment without acceptance and committee approval.

## Acceptance criteria

1. Given a valid submission, it remains private until approval; approved events appear in date order and archive by end date; organiser, links and copy-ready event details are available; rejection/withdrawal removes public visibility.

## Dependencies and decisions

- Existing event workflow; committee editorial policy.

## Verification

- Test normal, boundary and failure cases; exercise real PHP/MySQL/public browser paths where relevant. Record evidence in currentIncrement; run relevant existing regression tests and markup checks.

## Change history

- 2026-12-10: created — legacy requirements migration.
