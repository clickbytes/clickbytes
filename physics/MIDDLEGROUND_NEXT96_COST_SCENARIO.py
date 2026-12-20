"""Illustrative propagation workload using immutable native fixture medians."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import statistics
import subprocess

REVISION="5b94ff25339bb34ebaf9a9264c2ab7e4d09f1fcc"
PREFIX="docs/material-time/mg-rel-05/"
FILES=("tasks.jsonl","tasks-addendum.jsonl",
       "deduction/next-decision-N-correction/benchmark.json",
       "deduction/next-decision-N-supplement/benchmark-large.json")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sto-dir",type=Path,required=True)
    args=parser.parse_args()
    content={name:subprocess.check_output(["git","-C",str(args.sto_dir),"show",REVISION+":"+PREFIX+name])
             for name in FILES}
    rows=[json.loads(line) for name in FILES[:2] for line in content[name].splitlines()]
    probes=[r for r in rows if r["kind"]=="probe"]
    assert len({r["id"] for r in probes})==len(probes)==7680
    assert all(r["task"]["family"]==50 and r["task"]["grammar"] in ("TD","B") for r in probes)
    counts=Counter(r["generation"] for r in probes)
    assert counts=={g:1536 for g in range(3,8)}
    timings=defaultdict(list)
    sizes=defaultdict(list)
    for row in json.loads(content[FILES[2]])["rows"]:
        timings[row["g"],row["method"]].append(row["seconds"])
        sizes[row["g"],row["method"]].append(row["bytes"])
    for fixture in json.loads(content[FILES[3]])["fixtures"]:
        for row in fixture["methods"]:
            assert row["status"]=="COMPUTED"
            timings[fixture["g"],row["method"]].append(row["seconds"])
            sizes[fixture["g"],row["method"]].append(row["bytes"])
    scenario=[]
    for g in sorted(counts):
        legacy=statistics.median(timings[g,"legacy"])
        corrected=statistics.median(timings[g,"corrected"])
        scenario.append(dict(g=g,probe_ids=counts[g],scope="synthetic" if g<=5 else "one native history, both roots/tags",
                             benchmark_instances_per_method=len(timings[g,"legacy"]),
                             legacy_median_s=legacy,corrected_median_s=corrected,
                             illustrative_legacy_hours=counts[g]*legacy/3600,
                             illustrative_corrected_hours=counts[g]*corrected/3600,
                             legacy_summary_bytes=counts[g]*statistics.median(sizes[g,"legacy"]),
                             corrected_summary_bytes=counts[g]*statistics.median(sizes[g,"corrected"])))
    totals={field:sum(r[field] for r in scenario) for field in
            ("illustrative_legacy_hours","illustrative_corrected_hours","legacy_summary_bytes","corrected_summary_bytes")}
    print(json.dumps(dict(source_commit=REVISION,input_sha256={k:hashlib.sha256(v).hexdigest() for k,v in content.items()},
                          assumption="one representative fixture median per task at that size, serial propagation plus summaries only",
                          scenarios=scenario,totals=totals,
                          legacy_g7_fraction=scenario[-1]["illustrative_legacy_hours"]/totals["illustrative_legacy_hours"]),
                     indent=2,allow_nan=False))

if __name__=="__main__":
    main()
