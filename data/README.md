# Data Sources

The following deterministic synthetic tables model a reporting pipeline for an employer-sponsored metabolic-health program. Identifiers, outcomes, and exception events are fictional.

- `member_enrollment.csv` — member-level enrollment channel, employer segment, and enrollment date.
- `care_intake_events.csv` — intake attempt and completion events at member grain.
- `monthly_program_outcomes.csv` — member-month persistence and outcome fields.
- `data_quality_exceptions.csv` — validation exceptions, ownership, severity, and resolution state.
- `report_refresh_runs.csv` — refresh timestamps, duration, status, and freshness-SLA outcome.
