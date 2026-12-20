"""Read-only E1 terminal-state coverage check, not a scientific readout."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import time
from collections import Counter

def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--production",type=Path,required=True)
    args=parser.parse_args()
    native=args.production.resolve()/"docs/material-time/mg-rel-05"
    sys.path.insert(0,str(native))
    import campaign
    rows,release=campaign.validate_release(native/"PILOT-RELEASE.json",campaign.load_plan())
    revision=release["code_sha256"]
    selected=[r for r in rows if "E1" in r["experiments"]]
    assert len(selected)==len({r["id"] for r in selected})==832
    assert Counter(r["kind"] for r in selected)=={"growth":80,"depth":752}
    start=time.monotonic()
    state_hashes={}
    counts=Counter()
    for row in selected:
        path=campaign.state_path(row)
        before=sha(path) if path.exists() else None
        value=campaign.state(row,revision)
        after=sha(path) if path.exists() else None
        assert before==after,row["id"]
        counts[value["status"]]+=1
        if value["status"]=="COMPUTED":
            assert campaign.check_output(row),row["id"]
        state_hashes[row["id"]]=after
    for row in selected:
        path=campaign.state_path(row)
        assert (sha(path) if path.exists() else None)==state_hashes[row["id"]],row["id"]
    print(json.dumps(dict(scope="read-only native E1 subset coverage; not a drained-window scientific readout",
          release_sha256=sha(native/"PILOT-RELEASE.json"),code_revision=revision,counts=dict(counts),
          states=state_hashes,seconds=time.monotonic()-start),indent=2,sort_keys=True))

if __name__=="__main__":
    main()
