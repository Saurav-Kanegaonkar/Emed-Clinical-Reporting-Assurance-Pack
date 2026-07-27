# eMed Clinical Reporting Assurance Pack

## Motivation

Employer-sponsored GLP-1 programs need reporting that is both fast and trustworthy: a late or incorrect member record can distort adherence, clinical-risk, and cost-avoidance decisions. This project demonstrates a practical quality-control layer for the reporting workflow before management review.

## What this project is

A reproducible, synthetic healthcare analytics pack that combines member enrollment, care-intake events, monthly program outcomes, data-quality exceptions, and report-refresh logs. It uses SQL validation patterns and a Python standard-library analysis to produce decision-ready trend, quality, and prioritization outputs.

## Why this problem matters

Operations leaders need to decide whether to focus on intake completion, persistence support, or reporting remediation. That decision is unsafe when source completeness, validity, and refresh timeliness are unmeasured. The pack separates program performance signals from the reliability of the data that carries them.

## Data or evidence used

All records are deterministic synthetic data; they are designed to resemble operational source tables, not real eMed members or clinical results. The metric framing aligns to public eMed themes (adherence monitoring, longitudinal outcomes, and employer value) and healthcare reporting controls (completeness, validity, consistency, and timeliness). See [data_dictionary.md](data_dictionary.md) and [data/README.md](data/README.md).

## How the project works

1. Generate five source-style tables representing enrollment, intake, monthly outcomes, quality exceptions, and refresh runs.
2. Run SQL checks for missing values, duplicate member-month outcomes, invalid biomarker values, and stale report refreshes.
3. Aggregate trend, exception, and prioritization measures; produce a management-ready findings file and rendered evidence.

## Outputs and views

| Output | Decision supported |
| --- | --- |
| `monthly_program_summary.csv` | Whether persistence and outcomes are improving by month |
| `quality_priority_queue.csv` | Which quality rules should be remediated first |
| `reporting_sla_summary.csv` | Whether reporting freshness meets the operating target |
| `executive_summary.svg` | The combined management view |
| `quality_rule_priority.svg` | Exception volume and remediation priority |

### Management reporting snapshot

![Executive reporting snapshot](docs/images/executive_summary.svg)

The snapshot shows enrollment-to-intake completion, six-month persistence, average weight change, report timeliness, and the open exception burden. It supports the weekly operations review.

### Quality remediation queue

![Quality rule priority](docs/images/quality_rule_priority.svg)

This ranked view converts data-quality exceptions into a focused remediation sequence, prioritizing rules with the largest open volume and the highest estimated reporting exposure.

## What the analysis says

The generated scenario shows intake completion remaining below the 95% operating target in the final two months, while one feed-level completeness rule drives the largest unresolved exception volume. Refresh reliability is generally strong but misses the 24-hour SLA in a defined subset of runs. The output deliberately distinguishes these simulated findings from real company performance.

## Recommendations

1. **Fix enrollment-feed completeness before broadening management reporting.** It is the highest-volume open exception class in the generated queue and can bias intake and persistence denominators.
2. **Add a pre-publication freshness gate.** Hold distribution when a dashboard extract exceeds 24 hours; publish the incident owner and next refresh estimate alongside the report.
3. **Create an intake-completion recovery queue.** Route enrolled members without a completed intake within seven days to operations outreach, then track weekly recovery rate.
4. **Measure after action.** Target 95% intake completion, at least 98% reporting-SLA attainment, and a declining open-exception rate; review segmented outcomes before attributing changes to an intervention.

## Repository structure

```text
data/                         synthetic source-style tables
analysis/                     SQL controls, plan, findings, generated outputs
scripts/generate_analysis.py  deterministic data and evidence generator
docs/images/                  rendered SVG evidence for review
```

## How to run or inspect

Requires Python 3.10+ and no third-party packages.

```bash
python3 scripts/generate_analysis.py
sqlite3 :memory: < analysis/sql_checks.sql
```

Open the SVG files in `docs/images/`, inspect CSV outputs in `analysis/outputs/`, and read [analysis/executive_findings.md](analysis/executive_findings.md) for methods, findings, and caveats.

## Caveats and limitations

The data is synthetic, deterministic, and intentionally limited to reporting operations. It does not estimate clinical efficacy, medical cost savings, causal effects, or real eMed performance. Any production implementation would require privacy review, clinical governance, source-system lineage, and approved metric definitions.
