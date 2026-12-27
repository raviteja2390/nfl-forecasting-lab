# Forecast archive capacity

The collector checks each save against a **100 MB compressed write budget**.
It counts new and changed gzip payloads, including updated reports, at their
full compressed size. An unchanged file costs zero against that budget.
The 30 MB uncompressed limit on each input still applies.

The previous 500 MB ceiling counted the entire history on every save. In
December 2026, only 227,170 bytes remained under that ceiling. A routine
collection could succeed and then fail to persist. Total size now triggers
a warning at 400 MB and does not block small updates.

## Preservation and verification

The archive still uses manifest version 1, the same gzip paths and SHA-256
checksums. A save checks for missing files, changed immutable evidence and
an oversized update before writing payloads. Earlier predictions and receipts
remain in place. The workflow restores and verifies the archive before each
collection and pushes a normal fast-forward commit. A disk or push failure
still fails the run.

The pre-repair checkpoint is [9312ae90](https://github.com/raviteja2390/nfl-forecasting-lab/tree/9312ae909395754eed2559a4b7978039445aee79).
It has 531 forecasts for 177 games. Compare its manifest with the current
one to check that every previous path remains and each immutable record
has the same size and hash. Never force-push that checkpoint over newer data.
A checkpoint in this repository shares its failure modes. Keep an independent
backup before migrating.

## Monitoring

Read `forecast-state/reports/storage-health.json` or the Markdown report.
`compressedBytes` and `fileCount` cover all compressed archive payloads.
`updateBytes`, `updateFiles` and `updateLimitBytes` cover a single save.
These replace the previous total-limit and remaining-space fields.
The capacity warning is distinct from collector health. Check
`collector-status.json`, the successful push and the latest forecast report.

Monitor repository history, runner disk space and elapsed checkout and
restore time. Plan separate archival storage as these grow. The write budget
does not cover Git history or guarantee runner capacity. If a save exceeds
the budget, inspect the new inputs and preserve the previous state. Do not
delete evidence, backdate observations or fill a missed forecast window.
