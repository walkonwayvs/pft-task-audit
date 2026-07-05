#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_tests.py — proves the task auditor CATCHES problems, not just that it passes
clean tasks. Runs pft_task_audit against the real fixtures (expected verdict +
the specific check that must fail) and exits non-zero if any case misbehaves.

    python3 tests/run_tests.py
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
AUDIT = os.path.join(ROOT, "pft_task_audit.py")

# path -> (status arg, expected verdict, check that must be FAIL or None)
CASES = {
    "../fixtures/rewarded-task.json":  ("rewarded", "CONSISTENT",   None),
    "../fixtures/real-refusal.json":   ("refused",  "CONSISTENT",   None),
    "../fixtures/phantom-refusal.json":("refused",  "INCONSISTENT", "C4_status_backed"),
    "broken/chain_gap.json":           ("rewarded", "INCONSISTENT", "C3_transition_chain"),
    "broken/illegal_transition.json":  ("rewarded", "INCONSISTENT", "C3_transition_chain"),
    "broken/multi_task.json":          ("rewarded", "INCONSISTENT", "C2_single_task"),
}

def run_case(rel, status):
    import tempfile, glob
    path = os.path.join(HERE, rel)
    outdir = tempfile.mkdtemp()   # isolated dir per case, no cross-contamination
    subprocess.run([sys.executable, AUDIT, path, "--status", status, "--out-dir", outdir],
                   capture_output=True, text=True)
    files = glob.glob(os.path.join(outdir, "task-audit-*.json"))
    return json.load(open(files[0])) if files else None

def main():
    passed = 0
    for rel, (status, want_verdict, want_fail) in CASES.items():
        obj = run_case(rel, status)
        verdict = obj["verdict"]
        checks = {c["id"]: c["status"] for c in obj["checks"]}
        ok = verdict == want_verdict
        detail = f"verdict={verdict}"
        if want_fail:
            ok = ok and checks.get(want_fail) == "FAIL"
            detail += f", {want_fail}={checks.get(want_fail)}"
        mark = "PASS" if ok else "XXXX"
        name = rel.replace("../fixtures/","").replace("broken/","").replace(".json","")
        print(f"[{mark}] {name:22} expect {want_verdict:12} | {detail}")
        passed += ok
    print(f"\n{passed}/{len(CASES)} cases behaved as expected.")
    sys.exit(0 if passed == len(CASES) else 1)

if __name__ == "__main__":
    main()
