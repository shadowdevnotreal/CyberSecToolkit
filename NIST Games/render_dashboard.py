
#!/usr/bin/env python3
import json, datetime, statistics as stats

FN = ["GV","ID","PR","DE","RS","RC"]

def avg(lst):
    return round(stats.mean(lst), 1) if lst else 0.0

def badge(pct, prof, dev):
    if pct >= prof: return "🟢 Proficient"
    if pct >= dev:  return "🟡 Developing"
    return "🔴 Needs Review"

def last3(events):
    tail = events[-3:]
    return " · ".join(f"{e['type'].capitalize()}-{e['function']}:{e['score']}%" for e in tail) if tail else "—"

def main():
    with open("nist_csf_progress.json") as f:
        data = json.load(f)

    prof = data["kpis"]["targets"]["proficient"]
    dev  = data["kpis"]["targets"]["developing"]

    per_fn = {}
    for k in FN:
        q = data["functions"][k]["quiz_scores"]
        s = data["functions"][k]["scenario_scores"]
        qc, sc = avg(q), avg(s)
        comb = round((qc*0.6 + sc*0.4), 1)  # weight quizzes higher
        per_fn[k] = {"q": qc, "s": sc, "c": comb, "badge": badge(comb, prof, dev)}

    overall = round(avg([per_fn[k]["c"] for k in FN]), 1)
    overall_badge = badge(overall, prof, dev)
    strongest = max(FN, key=lambda k: per_fn[k]["c"])
    weakest  = min(FN, key=lambda k: per_fn[k]["c"])

    ctx = {
        "name": data["student"]["name"],
        "cohort": data["student"]["cohort"],
        "last_updated": datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
        "overall_avg": overall,
        "overall_badge": overall_badge,
        "event_count": len(data.get("events", [])),
        "proficient": prof, "developing": dev,
        "gv_q": per_fn["GV"]["q"], "gv_s": per_fn["GV"]["s"], "gv_c": per_fn["GV"]["c"], "gv_badge": per_fn["GV"]["badge"],
        "id_q": per_fn["ID"]["q"], "id_s": per_fn["ID"]["s"], "id_c": per_fn["ID"]["c"], "id_badge": per_fn["ID"]["badge"],
        "pr_q": per_fn["PR"]["q"], "pr_s": per_fn["PR"]["s"], "pr_c": per_fn["PR"]["c"], "pr_badge": per_fn["PR"]["badge"],
        "de_q": per_fn["DE"]["q"], "de_s": per_fn["DE"]["s"], "de_c": per_fn["DE"]["c"], "de_badge": per_fn["DE"]["badge"],
        "rs_q": per_fn["RS"]["q"], "rs_s": per_fn["RS"]["s"], "rs_c": per_fn["RS"]["c"], "rs_badge": per_fn["RS"]["badge"],
        "rc_q": per_fn["RC"]["q"], "rc_s": per_fn["RC"]["s"], "rc_c": per_fn["RC"]["c"], "rc_badge": per_fn["RC"]["badge"],
        "strongest_fn": strongest, "strongest_pct": per_fn[strongest]["c"],
        "weakest_fn": weakest,  "weakest_pct": per_fn[weakest]["c"],
        "last3": last3(data.get("events", [])),
        "recommended_lab": {
            "GV": "Lab 4 – BIOS/UEFI + Change Control (process discipline)",
            "ID": "Lab 7 – Network Adapter Configuration (asset/IP insight)",
            "PR": "Lab 9/10 – Windows Defender & NTFS permissions",
            "DE": "Lab 8 – Log File Analysis",
            "RS": "Lab 11 – Metasploit (controlled IR workflow)",
            "RC": "Lab 5 – Windows Install & Backup/Restore drill"
        }[weakest]
    }

    with open("nist_csf_dashboard.md", "r") as f:
        tpl = f.read()
    for k,v in ctx.items():
        tpl = tpl.replace(f"{{{{{k}}}}}", str(v))

    with open("nist_csf_dashboard_rendered.md", "w") as f:
        f.write(tpl)

    print("Rendered: nist_csf_dashboard_rendered.md")

if __name__ == "__main__":
    main()
