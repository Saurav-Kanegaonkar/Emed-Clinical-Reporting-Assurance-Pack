"""Generate deterministic synthetic data and rendered evidence with only Python stdlib."""
from __future__ import annotations
import csv, random
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT, IMG = ROOT / "data", ROOT / "analysis" / "outputs", ROOT / "docs" / "images"
random.seed(20260727)

def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)

def svg(path, title, subtitle, bars, accent):
    width, height, left, baseline = 1080, 620, 90, 500
    maximum = max(value for _, value in bars) or 1
    gap = 34; bar_width = (width-left-80-gap*(len(bars)-1))/len(bars)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">', '<rect width="100%" height="100%" fill="#f8fafc"/>', f'<text x="{left}" y="62" font-family="Arial" font-weight="700" font-size="30" fill="#102a43">{title}</text>', f'<text x="{left}" y="94" font-family="Arial" font-size="16" fill="#486581">{subtitle}</text>', f'<line x1="{left}" y1="{baseline}" x2="1010" y2="{baseline}" stroke="#bcccdc" stroke-width="2"/>']
    for index, (label, value) in enumerate(bars):
        x = left + index * (bar_width + gap); chart_height = 340 * value / maximum; y = baseline-chart_height
        out += [f'<rect x="{x:.0f}" y="{y:.0f}" width="{bar_width:.0f}" height="{chart_height:.0f}" rx="8" fill="{accent}"/>', f'<text x="{x+bar_width/2:.0f}" y="{y-12:.0f}" text-anchor="middle" font-family="Arial" font-weight="700" font-size="18" fill="#102a43">{value:.1f}</text>', f'<text x="{x+bar_width/2:.0f}" y="{baseline+30}" text-anchor="middle" font-family="Arial" font-size="13" fill="#486581">{label}</text>']
    out.append("</svg>"); path.write_text("\n".join(out))

def main():
    for folder in (DATA, OUT, IMG): folder.mkdir(parents=True, exist_ok=True)
    start = date(2026, 1, 1); members, intakes, outcomes = [], [], []
    segments = ["Enterprise", "Mid-market", "Public sector"]
    channels = ["Benefits portal", "Care navigator", "Email campaign"]
    for index in range(1200):
        member_id = f"M{100000+index}"; enrolled = start + timedelta(days=random.randrange(180)); completed = random.random() < .932
        members.append({"member_id":member_id,"enrollment_date":enrolled.isoformat(),"employer_segment":random.choice(segments),"enrollment_channel":random.choice(channels),"state":random.choice(["CA","TX","FL","NY","IL"])})
        intakes.append({"intake_id":f"I{index+1:05d}","member_id":member_id,"event_date":(enrolled+timedelta(days=random.randrange(1,11))).isoformat(),"intake_status":"completed" if completed else random.choice(["pending","abandoned"]),"days_from_enrollment":random.randrange(1,11)})
        for month in range(1, 7):
            active = int(completed and random.random() < (.97-.035*month))
            outcomes.append({"member_id":member_id,"report_month":f"2026-{month:02d}-01","program_month":month,"active_flag":active,"weight_change_pct":round((-0.65*month+random.gauss(0,.7)) if active else 0,2),"hba1c_change":round((-.05*month+random.gauss(0,.08)) if active else 0,2)})
    write_csv(DATA/"member_enrollment.csv", members); write_csv(DATA/"care_intake_events.csv", intakes); write_csv(DATA/"monthly_program_outcomes.csv", outcomes)
    rules = [("Enrollment feed: missing employer segment","high",.34),("Outcome feed: missing active flag","high",.23),("Intake feed: invalid status","medium",.17),("Outcome feed: duplicate member month","medium",.15),("Refresh metadata: missing completion timestamp","low",.11)]
    exceptions = []
    for index in range(420):
        rule, severity, _ = random.choices(rules, weights=[item[2] for item in rules])[0]; resolved = random.random() < {"high":.55,"medium":.68,"low":.82}[severity]
        exceptions.append({"exception_id":f"DQ{index+1:05d}","detected_date":(start+timedelta(days=random.randrange(180))).isoformat(),"rule_name":rule,"severity":severity,"status":"resolved" if resolved else "open","owner_team":random.choice(["Data engineering","Analytics","Operations"]),"estimated_rows_affected":random.randrange(8,130)})
    write_csv(DATA/"data_quality_exceptions.csv", exceptions)
    refreshes=[]
    for index in range(180):
        success = random.random() < .955; duration = random.randrange(8,72)
        refreshes.append({"run_id":f"R{index+1:04d}","report_name":random.choice(["Operations weekly","Employer outcomes","Quality scorecard"]),"completed_at":(datetime(2026,1,1,8)+timedelta(hours=index*24)).isoformat(),"duration_minutes":duration,"status":"success" if success else "failed","sla_met":int(success and duration<=60)})
    write_csv(DATA/"report_refresh_runs.csv", refreshes)
    monthly = defaultdict(lambda:[0,0,0,0.0])
    for row in outcomes:
        values=monthly[row["report_month"]]; values[0]+=1; values[1]+=int(row["active_flag"]); values[2]+=int(row["program_month"]==6 and row["active_flag"]); values[3]+=float(row["weight_change_pct"])
    intake_completion = sum(row["intake_status"]=="completed" for row in intakes)/len(intakes)*100
    summary=[]
    for month, values in sorted(monthly.items()): summary.append({"report_month":month,"intake_completion_pct":round(intake_completion,1),"active_rate_pct":round(values[1]/values[0]*100,1),"six_month_persistence_pct":round(values[2]/1200*100,1),"avg_weight_change_pct":round(values[3]/max(values[1],1),2)})
    write_csv(OUT/"monthly_program_summary.csv", summary)
    grouped=defaultdict(list)
    for row in exceptions: grouped[row["rule_name"]].append(row)
    weights={"high":3,"medium":2,"low":1}; queue=[]
    for rule, rows in grouped.items():
        open_rows=[row for row in rows if row["status"]=="open"]; exposure=sum(int(row["estimated_rows_affected"]) for row in open_rows); severity=max(weights[row["severity"]] for row in rows)
        queue.append({"rule_name":rule,"open_exceptions":len(open_rows),"estimated_rows_affected":exposure,"max_severity":severity,"priority_score":round(len(open_rows)*severity+exposure/25,1)})
    queue.sort(key=lambda row:row["priority_score"], reverse=True); write_csv(OUT/"quality_priority_queue.csv", queue)
    grouped_sla=defaultdict(lambda:[0,0,0])
    for row in refreshes:
        values=grouped_sla[row["report_name"]]; values[0]+=1; values[1]+=int(row["status"]=="success"); values[2]+=int(row["sla_met"])
    sla=[{"report_name":name,"runs":values[0],"success_rate_pct":round(values[1]/values[0]*100,1),"sla_attainment_pct":round(values[2]/values[0]*100,1)} for name,values in grouped_sla.items()]; write_csv(OUT/"reporting_sla_summary.csv", sla)
    last=summary[-1]; overall_sla=sum(int(row["sla_met"]) for row in refreshes)/len(refreshes)*100; open_count=sum(row["status"]=="open" for row in exceptions)
    svg(IMG/"executive_summary.svg", "Clinical reporting assurance snapshot", "Synthetic operational data · final-month values or current-state measures", [("Intake completion",last["intake_completion_pct"]),("Active rate",last["active_rate_pct"]),("6-mo persistence",last["six_month_persistence_pct"]),("Report SLA",overall_sla),("Open exceptions",open_count)], "#168aad")
    svg(IMG/"quality_rule_priority.svg", "Data-quality remediation priority", "Priority combines open volume, severity, and estimated reporting exposure", [(row["rule_name"].split(":")[0],row["priority_score"]) for row in queue], "#f59e0b")
    print(f"Generated {len(members)} enrollments, {len(outcomes)} member-month outcomes, {len(exceptions)} exceptions, and {len(refreshes)} refresh runs.")

if __name__ == "__main__": main()
