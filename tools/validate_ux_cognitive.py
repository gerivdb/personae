#!/usr/bin/env python3
"""Validate ux-cognitive v2.1 staging: positive + negative tests, public-safe."""
import copy, pathlib, re, sys
import yaml

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent.parent
UX = ROOT / "ux-cognitive"
GATES = ["destruction","deletion","push","merge","schema","cost","publication","resident_process","exposure"]
MANIFEST = ["identity","scope","inputs","outputs","invariants","canonicity_status","owner","router","closure_criterion"]
PRIVATE = re.compile(r"(/home/|~/|workspace/|\.pem|@gmail|@.*\.com)", re.I)

def load(p): return yaml.safe_load(pathlib.Path(p).read_text())
def check_profile(p, schema):
    errs = []
    for f in schema["required_profile_fields"]:
        if f not in p: errs.append(f"missing:{f}")
    m = p.get("shard_manifest") or {}
    if set(m) == {"required"}: errs.append("manifest_not_instantiated")
    for f in MANIFEST:
        if not m.get(f): errs.append(f"manifest_missing:{f}")
    if (p.get("gates") or {}).get("only_irreversible") != GATES: errs.append("gates_drift")
    if (p.get("decision_model") or {}).get("gates_only_irreversible") != GATES: errs.append("decision_gates_drift")
    for name, s in (p.get("signals") or {}).items():
        if not isinstance(s, dict) or not {"interpretation","action","encode_durably"} <= set(s):
            errs.append(f"signal_unstructured:{name}")
    ptr = ((p.get("crossrefs") or {}).get("private_profile_pointer") or {})
    if set(ptr) != {"target","resolution_mode","validation_mode"}: errs.append("private_pointer_unstructured")
    if PRIVATE.search(str(ptr.get("target",""))): errs.append("private_pointer_leaks")
    for ref in (p.get("validation") or {}).get("scenarios", []):
        if not (ROOT / ref).exists(): errs.append(f"scenario_unresolved:{ref}")
    if len((p.get("validation") or {}).get("negative_tests", [])) < 3: errs.append("negative_tests_lt_3")
    if p.get("status") != "proposed": errs.append("status_not_proposed")
    return errs

def main():
    schema = load(UX/"schema-v2.yaml"); prof = load(UX/"profiles/arbitrator-shard.yaml")
    errs = check_profile(prof, schema)
    scen = [ROOT/ref for ref in prof["validation"]["scenarios"]]
    for sp in scen:
        s = load(sp)
        for f in schema["required_scenario_fields"]:
            if f not in s: errs.append(f"{sp.name}:missing:{f}")
        if s.get("profile_ref") != prof["profile_id"]: errs.append(f"{sp.name}:profile_ref")
        if (s.get("gate") or {}).get("only_irreversible") != GATES: errs.append(f"{sp.name}:gates_drift")
    mig = load(UX/"migration-legacy.yaml")
    if mig["profiles"]["v2_instance"] != ["arbitrator-shard"]: errs.append("migration_v2")
    # public-safe scan of staging payload
    payload = [UX/"schema-v2.yaml", UX/"profiles/arbitrator-shard.yaml", UX/"migration-legacy.yaml"] + scen + list((ROOT/"docs/adr").glob("*ux-cognitive-v2-1*"))
    for p in payload:
        if p.is_file() and PRIVATE.search(p.read_text(errors="replace")):
            errs.append(f"private_marker:{p.relative_to(ROOT)}")
    print("POSITIVE", "OK" if not errs else errs, f"scenarios={len(scen)}")
    neg = {}
    m1 = copy.deepcopy(prof); m1["shard_manifest"] = {"required": MANIFEST}; neg["manifest_list_only"] = check_profile(m1, schema)
    m2 = copy.deepcopy(prof); del m2["shard_manifest"]["closure_criterion"]; neg["no_closure"] = check_profile(m2, schema)
    m3 = copy.deepcopy(prof); m3["gates"]["only_irreversible"] = GATES[:-1]; neg["gates_drift"] = check_profile(m3, schema)
    m4 = copy.deepcopy(prof); m4["crossrefs"]["private_profile_pointer"]["target"] = "~/workspace/private"; neg["private_leak"] = check_profile(m4, schema)
    m5 = copy.deepcopy(prof); m5["validation"]["scenarios"] = ["ux-cognitive/scenarios/absent.yaml"]; neg["scenario_absent"] = check_profile(m5, schema)
    ok = all(v for v in neg.values())
    for k, v in neg.items(): print("NEGATIVE", k, "REJECTED" if v else "ACCEPTED_DEFECT", v)
    print("RESULT", "PASS" if not errs and ok else "FAIL")
    return 0 if not errs and ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
