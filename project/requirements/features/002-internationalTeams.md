# 002: International teams

## Status

ToDo

## Outcome

Provide verified representative squad information.

## Context

Migrated from the pre-existing root requirements; implementation status requires verification.

## Scope

- Preserve stable team IDs, configurable age and gender categories, seasons, consented squad/staff, shared fixtures/results, historical records and legacy redirect; navigation superseded by 006.

## Out of scope

- Unrelated features; production deployment without acceptance and committee approval.

## Acceptance criteria

1. Approved teams can be added without new templates; draft teams hidden; historical squads labelled; fixture data consistent; legacy player-profile URL resolves.

## Dependencies and decisions

- 006, 010, 012; committee-approved team data.

## Verification

- Test normal, boundary and failure cases; exercise real PHP/MySQL/public browser paths where relevant. Record evidence in currentIncrement; run relevant existing regression tests and markup checks.

## Change history

- 2026-12-10: created — legacy requirements migration.
