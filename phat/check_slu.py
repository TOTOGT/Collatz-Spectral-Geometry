#!/usr/bin/env python3
"""Validate PHAT LEAN SLU jsonl records: JSON validity, required fields, enum membership, id uniqueness, dependency and supersedes resolution.
Read-only. Exit 1 on any error. The enum sets below are the values observed in the repository at creation time; adding a new value requires an
explicit edit here (a deliberate gate against silent status inflation)."""
import json, glob, sys, os
REQ = ["id","statement","source_fidelity","mathematical_validity","formal_verification","assumption_integrity","reconstruction_integrity","failure_class"]
CE_KINDS = {"EXACT_FINITE_SEARCH","EXACT_ARITHMETIC_CHECK","FLOATING_POINT_NUMERICS","RANDOMIZED_TEST","STATISTICAL_COMPARISON"}
ENUM = {
 "source_fidelity": {"SOURCE_ABSENT_LEAN_ONLY","SOURCE_UNREAD","UNVERIFIED_RECALL","EXACT_FROM_SOURCE"},
 "mathematical_validity": {"PROVED_INFORMAL_CHECKED","PROVED_INFORMAL_UNCHECKED","TRIVIAL_STATEMENT","CONJECTURE_OPEN","NOT_APPLICABLE_QUALITATIVE","COUNT_FORMULA_CHECKED","LITERATURE_RECALL_UNVERIFIED","UNDETERMINED"},
 "formal_verification": {"NONE","DRAFT_UNTESTED","COMPILED_NO_AXIOM_AUDIT","KERNEL_ACCEPTED_AXIOM_CLEAN"},   # KERNEL_VERIFIED is intentionally absent: it may only be granted by a Lean CI receipt, see tools/lean_axiom_report.py
 "assumption_integrity": {"CLEAN","NOT_ASSESSED","UNDECLARED_ASSUMPTION"},
 "reconstruction_integrity": {"NOT_STORED"},
 "failure_class": {"NONE","UNDERSPECIFIED_SOURCE"},
}
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
files = sorted(glob.glob(os.path.join(root,"**","slu-records*.jsonl"), recursive=True))
if "--only" in sys.argv: files=[sys.argv[sys.argv.index("--only")+1]]   # validate one file (used by phat/test_check_slu.py)
errs=[]; warns=[]; ids={}; recs=[]
STRICT="--strict-deps" in sys.argv
for f in files:
    for ln,l in enumerate(open(f,encoding="utf-8"),1):
        if not l.strip(): continue
        where=f"{os.path.relpath(f,root)}:{ln}"
        try: r=json.loads(l)
        except Exception as e: errs.append(f"{where}: invalid JSON ({e})"); continue
        for k in REQ:
            if k not in r or r[k] in ("",None): errs.append(f"{where}: missing field {k}")
        for k,allowed in ENUM.items():
            if k in r and r[k] not in allowed: errs.append(f"{where}: {k}={r[k]!r} not in allowed set")
        if r.get("formal_verification")=="KERNEL_ACCEPTED_AXIOM_CLEAN":
            kr=r.get("kernel_receipt")
            if not (isinstance(kr,dict) and kr.get("run_id") and kr.get("commit") and kr.get("axioms")): errs.append(f"{where}: KERNEL_ACCEPTED_AXIOM_CLEAN requires kernel_receipt with run_id, commit, axioms")
        if r.get("formal_verification")=="COMPILED_NO_AXIOM_AUDIT":
            cr=r.get("compile_receipt")
            if not (isinstance(cr,dict) and cr.get("run_id") and cr.get("commit") and cr.get("job")): errs.append(f"{where}: COMPILED_NO_AXIOM_AUDIT requires compile_receipt with run_id, commit, job")
        ce=r.get("computational_evidence")
        if ce is not None:
            if not (isinstance(ce,dict) and ce.get("kind") in CE_KINDS and all(ce.get(k) for k in ("script","log","scope","limits"))): errs.append(f"{where}: computational_evidence needs kind in {sorted(CE_KINDS)} and non-empty script, log, scope, limits")
            if r.get("mathematical_validity") in ("PROVED_INFORMAL_CHECKED","COUNT_FORMULA_CHECKED") and False: pass
        i=r.get("id")
        if i in ids: errs.append(f"{where}: duplicate id {i} (first at {ids[i]})")
        else: ids[i]=where
        recs.append((where,r))
res={}
for f in ([] if "--only" in sys.argv else glob.glob(os.path.join(root,"**","slu-dependency-resolution*.jsonl"),recursive=True)):
    for l in open(f,encoding="utf-8"):
        if l.strip():
            o=json.loads(l); res[(o["target"],o["original"])]=o
            if o["target"] not in ids: errs.append(f"resolution {o['id']}: target record missing")
            for q in o.get("refs",[]):
                if q not in ids: errs.append(f"resolution {o['id']}: ref {q!r} not a record id")
            if o["resolved_as"] not in {"RECORD","EXTERNAL_CLASSICAL","ELEMENTARY_IN_NOTE","AUDIT_NOTE"}: errs.append(f"resolution {o['id']}: bad resolved_as")
            if o["resolved_as"]=="RECORD" and not o.get("refs"): errs.append(f"resolution {o['id']}: RECORD resolution without refs")
used=set()
for where,r in recs:
    deps=r.get("dependencies",[]); deps=[deps] if isinstance(deps,str) else deps
    for d in deps+([r["supersedes"]] if r.get("supersedes") else []):
        if d in ids: continue
        if (r["id"],d) in res: used.add((r["id"],d)); continue
        (errs if STRICT else warns).append(f"{where}: unresolved reference {d!r}")
print(f"SLU files: {len(files)}, records: {len(recs)}, errors: {len(errs)}, unresolved-dependency warnings: {len(warns)}")
ext=sum(1 for k in used if res[k]["resolved_as"]=="EXTERNAL_CLASSICAL")
print(f"dependencies classified by resolution file: {len(used)} (of which classical external results cited, not verified here: {ext}; internal record references: {sum(1 for k in used if res[k]['resolved_as']=='RECORD')})")
print("NOTE: existing records carry free-text dependencies; unresolved ones are WARNINGS unless --strict-deps is given. A warning is not a pass of dependency integrity.")
for w in warns: print("WARN",w)
for e in errs: print("ERROR",e)
sys.exit(1 if errs else 0)
