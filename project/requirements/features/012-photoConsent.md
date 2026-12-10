# 012: Photography and video consent

## Status

ToDo

## Outcome

Record and honour appropriate individual photo consent.

## Context

Committee meeting 2026-12-10 and subsequent website design discussion.

## Scope

- Explicit yes/no where applicable, purpose and withdrawal, restricted audit and no public consent records; agree policy before enabling collection; club representative cannot consent for all members; no unauthorised images.

## Out of scope

- Unrelated features; production deployment without acceptance and committee approval.

## Acceptance criteria

1. Consent choices are optional and distinguish unanswered from no; withdrawal handled under agreed policy; unapproved media not published; public API excludes consent data.

## Dependencies and decisions

- Committee/IFA policy, 004; ADR pending.

## Verification

- Test normal, boundary and failure cases; exercise real PHP/MySQL/public browser paths where relevant. Record evidence in currentIncrement; run relevant existing regression tests and markup checks.

## Change history

- 2026-12-10: created — committee feedback and follow-up design.
