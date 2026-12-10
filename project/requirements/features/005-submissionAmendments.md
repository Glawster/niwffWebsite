# 005: Submission amendments and guided schedules

## Status

ToDo

## Outcome

Support corrections and structured venues and schedules.

## Context

Migrated from the pre-existing root requirements; implementation status requires verification.

## Scope

- Preserve separate admin maintenance, audited edits, secure expiring single-use amendment links (14 days configurable), immutable private contact, same reference, revision snapshots, approved venue catalogue and manual/no-JS fallback.

## Out of scope

- Unrelated features; production deployment without acceptance and committee approval.

## Acceptance criteria

1. Real resubmission retains reference and returns pending; expired/reused links fail; approved venue options sorted/deduplicated; invalid venue/time rejected; existing free text preserved.

## Dependencies and decisions

- 004, 008.

## Verification

- Test normal, boundary and failure cases; exercise real PHP/MySQL/public browser paths where relevant. Record evidence in currentIncrement; run relevant existing regression tests and markup checks.

## Change history

- 2026-12-10: created — legacy requirements migration.
