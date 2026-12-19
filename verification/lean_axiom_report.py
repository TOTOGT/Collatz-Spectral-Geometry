#!/usr/bin/env python3
"""Lean verification gate. Two phases, no network, read-only on the repository.
  gen   <srcdir> <outdir> <module> [<module> ...]  : scan sources, write <outdir>/AxiomReport.lean (#print axioms for every theorem/lemma) and decls.json
  check <srcdir> <outdir> <lean_output.txt> <toolchain_file> <module> [...] : parse compiler output, write <outdir>/receipt.json, exit 1 on any violation
Violations: sorry/admit/axiom/unsafe/opaque/implemented_by/extern in source (comments stripped); sorryAx or any axiom outside
{propext, Classical.choice, Quot.sound} in a declaration's axiom list; a declared theorem with no axiom line in the output (not compiled / not reported);
statement text containing a bare `True` (vacuity flag).
Classification: THEOREM (theorem/lemma, passes the axiom gate), STATEMENT_ONLY (def ... : Prop with no proof), DEFINITION (other def).
A THEOREM here means only that the kernel accepted it; it says nothing about whether it matches its docstring. That review stays manual."""
import sys, re, json, hashlib, os, datetime
APPROVED = {"propext","Classical.choice","Quot.sound"}
BAD_TOKENS = [r"\bsorry\b", r"\badmit\b", r"^\s*axiom\b", r"\bunsafe\b", r"\bopaque\b", r"implemented_by", r"@\[extern", r"\bnative_decide\b"]
def strip_comments(s):
    out=[];i=0;depth=0;n=len(s)
    while i<n:
        if s.startswith("/-",i): depth+=1;i+=2;continue
        if depth and s.startswith("-/",i): depth-=1;i+=2;continue
        if depth: out.append("\n" if s[i]=="\n" else " ");i+=1;continue
        if s.startswith("--",i):
            while i<n and s[i]!="\n": i+=1
            continue
        out.append(s[i]);i+=1
    return "".join(out)
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
def scan(path):
    raw=open(path,encoding="utf-8").read(); s=strip_comments(raw)
    viol=[];decls=[];ns=[]
    for ln,line in enumerate(s.split("\n"),1):
        for t in BAD_TOKENS:
            if re.search(t,line,re.M): viol.append(f"{os.path.basename(path)}:{ln}: forbidden token /{t}/")
        m=re.match(r"\s*namespace\s+(\S+)",line)
        if m: ns.append(m.group(1)); continue
        m=re.match(r"\s*end\s+(\S+)\s*$",line)
        if m and ns and ns[-1]==m.group(1): ns.pop(); continue
        m=re.match(r"\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(theorem|lemma|def)\s+([^\s({:\[]+)(.*)$",line)
        if m:
            kind,name,rest=m.groups()
            full=".".join(ns+[name]) if not name.startswith("_root_.") else name[7:]
            decls.append(dict(file=os.path.basename(path),line=ln,kind=kind,name=full,head=rest.strip()[:160]))
    # statement-only: def with `: Prop` result
    for d in decls:
        if d["kind"]=="def": d["class"]="STATEMENT_ONLY" if re.search(r":\s*Prop\b",d["head"]+"") or re.search(r"\)\s*:\s*Prop\s*:=",d["head"]) or d["head"].rstrip().endswith(": Prop :=") or d["head"].startswith(": Prop") else "DEFINITION"
        else: d["class"]="THEOREM"
    return raw,decls,viol
def gen(src,out,mods):
    os.makedirs(out,exist_ok=True); alld=[];viol=[]
    for m in mods:
        raw,d,v=scan(os.path.join(src,m.replace(".","/")+".lean")); alld+=d; viol+=v
    # vacuity flag from statement head (single line only)
    for d in alld:
        d["vacuity_flag"]= d["class"]=="THEOREM" and bool(re.search(r"\bTrue\b",d["head"]))
    lines=[f"import {m}" for m in mods]+[""]+[f"#print axioms {d['name']}" for d in alld if d["class"]=="THEOREM"]
    open(os.path.join(out,"AxiomReport.lean"),"w").write("\n".join(lines)+"\n")
    json.dump(dict(decls=alld,source_violations=viol),open(os.path.join(out,"decls.json"),"w"),indent=1)
    print(f"declarations: {len(alld)}; theorems to report: {sum(d['class']=='THEOREM' for d in alld)}; statement-only: {sum(d['class']=='STATEMENT_ONLY' for d in alld)}; source violations: {len(viol)}")
def parse_reports(text):
    """Parse `#print axioms` output. Lean names may contain apostrophes (`foo'`, `foo''`, `a'b`), so the name is matched non-greedily up to the
    first `' ` that is immediately followed by one of the two report phrases. Returns (dict name -> axiom list, sorted list of duplicated names)."""
    rep={};dups=set()
    pat=re.compile(r"^'([^\n]+?)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",re.M)
    for m in pat.finditer(text):
        name=m.group(1); ax=[] if m.group(2) is None else [a.strip() for a in m.group(2).replace("\n"," ").split(",") if a.strip()]
        if name in rep: dups.add(name)
        rep[name]=ax
    return rep,sorted(dups)
def check(src,out,outfile,tcfile,mods):
    D=json.load(open(os.path.join(out,"decls.json"))); text=open(outfile,encoding="utf-8",errors="replace").read()
    rep,dups=parse_reports(text)
    errs=list(D["source_violations"]); rows=[]
    for dname in dups: errs.append(f"{dname}: duplicate axiom report in compiler output")
    for d in D["decls"]:
        r=dict(d)
        if d["class"]=="THEOREM":
            if d["name"] not in rep: r["axioms"]=None; r["verdict"]="NOT_REPORTED"; errs.append(f"{d['name']}: no axiom report (did not compile or name mismatch)")
            else:
                ax=rep[d["name"]]; r["axioms"]=ax; bad=[a for a in ax if a not in APPROVED]
                if bad: r["verdict"]="REJECTED_AXIOM"; errs.append(f"{d['name']}: axioms outside approved set: {bad}")
                else: r["verdict"]="KERNEL_ACCEPTED_AXIOM_CLEAN"
            if d.get("vacuity_flag"): errs.append(f"{d['name']}: statement contains bare True (vacuity flag, review by hand)")
        else: r["verdict"]=d["class"]
        rows.append(r)
    errlines=[l for l in text.split("\n") if re.search(r"\berror\b",l)]
    if errlines: errs.append(f"compiler output contains {len(errlines)} error line(s)")
    receipt=dict(created_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),toolchain=open(tcfile).read().strip(),
        sources={m:sha(os.path.join(src,m.replace(".","/")+".lean")) for m in mods},compiler_output_sha256=hashlib.sha256(text.encode()).hexdigest(),
        approved_axioms=sorted(APPROVED),declarations=rows,errors=errs,
        summary=dict(theorems_axiom_clean=sum(r["verdict"]=="KERNEL_ACCEPTED_AXIOM_CLEAN" for r in rows),statement_only=sum(r["verdict"]=="STATEMENT_ONLY" for r in rows),errors=len(errs)),
        disclaimer="KERNEL_ACCEPTED_AXIOM_CLEAN means the kernel accepted the declaration using only approved axioms. It does not establish that the statement matches its name or docstring.")
    json.dump(receipt,open(os.path.join(out,"receipt.json"),"w"),indent=1)
    print(json.dumps(receipt["summary"])); [print("ERROR",e) for e in errs]
    sys.exit(1 if errs else 0)
if __name__=="__main__":
    c=sys.argv[1]
    if c=="gen": gen(sys.argv[2],sys.argv[3],sys.argv[4:])
    elif c=="check": check(sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5],sys.argv[6:])
    else: sys.exit("usage")
