# ADR 001: Session classification and visitor preferences

## Status

Proposed

## Context

A club can host different gender and age sessions. Club-wide classification would hide relevant opportunities. Preferences must not require registration.

## Decision

Use session-level classification with a shared pure matching function independent of UI. Store optional viewing preferences in browser local storage, with defaults and failure fallback. Extend approved payloads compatibly; do not infer unknown legacy categories. Use the existing PHP/MySQL approval boundary and allowlisted public feed. Women match women and mixed; men match men only as requested, with mixed selectable separately. Separate eligibility from exact age-group selection. Essential general and safety material bypasses filtering.

## Consequences

Migration and approval regression tests are needed; local preferences are device-specific. No visitor profile or personal identifiers are required. Unknown data is not proof of eligibility. Revisit the physical schema only after reviewing existing JSON payload compatibility.

## Requirements

- [008](../requirements/features/008-sessionClassification.md)
- [009](../requirements/features/009-visitorPreferences.md)
- [010](../requirements/features/010-personalisedContent.md)
