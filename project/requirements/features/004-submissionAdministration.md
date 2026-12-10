# 004: Submission administration

## Status

ToDo

## Outcome

Maintain secure approval and publication of club and event records.

## Context

Migrated from the pre-existing root requirements; implementation status requires verification.

## Scope

- Preserve database-backed pending submissions, named admins, review decisions, audit, public allowlist, private contacts, CSRF, hashed passwords, credentials outside web root, retention and backups; duplicate management and shared rate limiting remain backlog.

## Out of scope

- Unrelated features; production deployment without acceptance and committee approval.

## Acceptance criteria

1. Real database tests prove only approved records publish, withdrawal removes them, unauthorised decisions fail and audit/private fields remain protected.

## Dependencies and decisions

- 001, 005, 013.

## Verification

- Test normal, boundary and failure cases; exercise real PHP/MySQL/public browser paths where relevant. Record evidence in currentIncrement; run relevant existing regression tests and markup checks.

## Change history

- 2026-12-10: created — legacy requirements migration.
