-- SQLite-oriented control queries. Load CSVs into similarly named tables before execution.

SELECT 'missing_enrollment_date' AS rule_name, COUNT(*) AS failing_rows
FROM member_enrollment WHERE enrollment_date IS NULL OR enrollment_date = '';

SELECT member_id, report_month, COUNT(*) AS duplicate_count
FROM monthly_program_outcomes
GROUP BY member_id, report_month HAVING COUNT(*) > 1;

SELECT 'invalid_weight_change' AS rule_name, COUNT(*) AS failing_rows
FROM monthly_program_outcomes WHERE weight_change_pct < -35 OR weight_change_pct > 20;

SELECT 'invalid_intake_status' AS rule_name, COUNT(*) AS failing_rows
FROM care_intake_events WHERE intake_status NOT IN ('completed', 'pending', 'abandoned');

SELECT report_name, COUNT(*) AS stale_runs
FROM report_refresh_runs WHERE sla_met = 0 GROUP BY report_name;
