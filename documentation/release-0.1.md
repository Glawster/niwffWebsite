# NIWFF 0.1 — Website rebuild baseline

Release 0.1 fixes the state of `main` after the 0.1a1 and 0.1a2 development
milestones as the first numbered website version. It adds no functional change
beyond 0.1a2.

## Included

- 0.1a1: rebuilt public NIWFF website, archived legacy content and derived club,
  competition, news and international-team records.
- 0.1a2: Submission Review, Club Maintenance and Event Maintenance; secure
  amendment links; guided multi-venue weekly schedules; reusable event venues;
  simplified shared footer and Resources Useful Links; nine historical club
  drafts with a dry-run-first importer (see [release-0.1a2.md](release-0.1a2.md)).

## Deployment gates

The 0.1a2 deployment gates still apply to any environment that has not yet
completed them: back up the database, apply `scripts/migrateAmendments.sql`,
configure `site_base_url` and email delivery, dry-run the historical club
import before applying it, and complete the acceptance checks in
[databaseWorkflows.md](databaseWorkflows.md).
