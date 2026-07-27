# Data Dictionary

| Table | Grain | Key fields | Purpose |
| --- | --- | --- | --- |
| `member_enrollment.csv` | member | `member_id`, `enrollment_date`, `employer_segment` | Enrollment cohort and operational segmentation |
| `care_intake_events.csv` | intake event | `member_id`, `event_date`, `intake_status` | Completion funnel and outreach queue |
| `monthly_program_outcomes.csv` | member-month | `member_id`, `report_month`, `active_flag`, `weight_change_pct` | Persistence and directional outcome reporting |
| `data_quality_exceptions.csv` | exception | `exception_id`, `rule_name`, `severity`, `status` | Data-quality correction workflow |
| `report_refresh_runs.csv` | refresh run | `run_id`, `completed_at`, `sla_met` | Timeliness and reporting availability |

### Metric definitions

- **Intake completion rate:** enrolled members with a completed intake event divided by enrolled members.
- **Six-month persistence:** members active in their sixth observed program month divided by eligible six-month cohort members.
- **Open exception rate:** open data-quality exceptions divided by total detected exceptions.
- **Reporting SLA attainment:** successful refresh runs completed within 24 hours divided by all completed runs.
- **Average weight change:** average synthetic percent change among active member-month records; descriptive only, not a clinical claim.
