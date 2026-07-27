# Analysis Plan

## Decision question

Which reporting-data corrections and workflow actions should management prioritize to maintain decision-ready program reporting?

## Workflow

1. Profile enrollment, intake, outcome, exception, and refresh sources by month and segment.
2. Apply SQL-style completeness, uniqueness, validity, and timeliness checks.
3. Calculate intake completion, six-month persistence, outcome direction, exception burden, and reporting SLA attainment.
4. Rank remediation work using unresolved volume, severity, and estimated reporting exposure.
5. Provide operational recommendations with post-action measures.

## EDA coverage

- Distribution: enrollment counts and refresh durations by month.
- Segments: employer segment and enrollment channel.
- Data quality: missing/invalid values, duplicate grain checks, status distribution, and stale refreshes.
- Trends: monthly intake completion, persistence, and active-member outcome direction.
- Outliers: exception rules with exceptional unresolved counts or severity.

## Statistical approach

This is descriptive reporting, not causal inference. Monthly rates use explicit denominators and avoid claims of treatment effect. A production extension would add confidence intervals, risk adjustment, missingness review, and clinical-governance sign-off.
