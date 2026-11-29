# Validation records

The original frozen release contains the following completed computational checks:

- [Complete portable core checks](../research/logs/portable_core_checks.log): explicit witnesses, literal distance search, full small-class enumeration, positive certificates and exact obstruction checks.
- [Complete portable finite replay](../research/logs/portable_finite_replay.log): 16-, 18-, 20- and 22-point classifications and obstruction checks.
- [Original environment](../research/logs/environment.txt) and [independent bottom-catalogue audit](../research/finite_classification/independent_audit/AUDIT.md).

This repository-format release preserves the original technical note and research snapshot without changing their bytes. Fresh checks of the reorganized layout on 29 November 2026:

- [Frozen snapshot and proof-copy integrity](snapshot_integrity.log).
- [Standalone witness check](witness_recheck.log).

The older full replay records are not presented as new executions solely because the files have been repackaged. The top-level scripts call the original portable scripts without changing their algorithms.
