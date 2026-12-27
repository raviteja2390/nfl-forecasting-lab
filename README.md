# NFL persistent research state

The cloud collector maintains this public branch. Each forecast, receipt and raw file has a gzip payload and a SHA-256 checksum in the manifest. Do not edit or force-push this branch.

See [reports](reports) and [collector status](collector-status.json) for current results. Code and operating instructions are on the main branch.

Capacity warnings begin at 400,000,000 compressed bytes. Each save may write up to 100,000,000 compressed bytes of new or changed payloads. See [storage health](reports/storage-health.md). Git history consumes additional space. Keep an independent backup.
