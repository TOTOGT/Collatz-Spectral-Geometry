#!/usr/bin/env python3
"""Regression tests for tools/lean_axiom_report.py parsing and gate logic (no Lean needed). Exit 1 on any failure."""
import sys, os, json, tempfile, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lean_axiom_report as R
ok = True
def t(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ")+name); ok &= bool(cond)
STD = "[propext, Classical.choice, Quot.sound]"
rep, d = R.parse_reports("'A.f' does not depend on any axioms\n'A.g' depends on axioms: "+STD+"\n")
t("plain names", rep == {"A.f": [], "A.g": ["propext","Classical.choice","Quot.sound"]} and d == [])
rep, d = R.parse_reports("'ThinMatDecoder.sum_inter_add_sum_diff'' depends on axioms: "+STD+"\n")
t("trailing apostrophe", list(rep) == ["ThinMatDecoder.sum_inter_add_sum_diff'"] and rep["ThinMatDecoder.sum_inter_add_sum_diff'"] == ["propext","Classical.choice","Quot.sound"])
rep, d = R.parse_reports("'X.f'' does not depend on any axioms\n")
t("double trailing apostrophe", list(rep) == ["X.f'"] )
rep, d = R.parse_reports("'X.a'b' depends on axioms: "+STD+"\n")
t("internal apostrophe", list(rep) == ["X.a'b"])
rep, d = R.parse_reports("'X.a'b'' depends on axioms: [propext]\n'X.c' does not depend on any axioms\n")
t("internal and trailing apostrophes plus neighbour", set(rep) == {"X.a'b'", "X.c"} and rep["X.a'b'"] == ["propext"])
rep, d = R.parse_reports("'X.f' depends on axioms: [propext]\n'X.f' depends on axioms: [propext]\n")
t("duplicate report detected", d == ["X.f"])
rep, d = R.parse_reports("'X.f' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]\n")
t("multi-line axiom list", rep["X.f"] == ["propext","Classical.choice","Quot.sound"])
rep, d = R.parse_reports("'X.f' depends on axioms: [sorryAx]\n")
t("sorryAx parsed", rep["X.f"] == ["sorryAx"])
# end-to-end gate via a temporary source directory
tmp = tempfile.mkdtemp(); src = os.path.join(tmp, "src"); out = os.path.join(tmp, "out"); os.makedirs(src)
open(os.path.join(src, "M.lean"), "w").write("namespace M\ntheorem a : 1 = 1 := rfl\ntheorem b' : 2 = 2 := rfl\ndef P : Prop := 1 = 1\nend M\n")
tc = os.path.join(tmp, "tc"); open(tc, "w").write("leanprover/lean4:vTEST\n")
def run(text):
    R.gen(src, out, ["M"])
    f = os.path.join(tmp, "o.txt"); open(f, "w").write(text)
    try: R.check(src, out, f, tc, ["M"])
    except SystemExit as e: return e.code
    return 0
t("gate passes: apostrophe name reported", run("'M.a' does not depend on any axioms\n'M.b'' depends on axioms: "+STD+"\n") == 0)
t("gate fails: missing report", run("'M.a' does not depend on any axioms\n") == 1)
t("gate fails: duplicate report", run("'M.a' does not depend on any axioms\n'M.a' does not depend on any axioms\n'M.b'' does not depend on any axioms\n") == 1)
t("gate fails: forbidden axiom", run("'M.a' does not depend on any axioms\n'M.b'' depends on axioms: [sorryAx]\n") == 1)
t("gate fails: custom axiom", run("'M.a' depends on axioms: [myAx]\n'M.b'' does not depend on any axioms\n") == 1)
t("gate fails: native_decide axiom", run("'M.a' depends on axioms: [Lean.ofReduceBool]\n'M.b'' does not depend on any axioms\n") == 1)
print("ALL PARSER TESTS PASSED" if ok else "SOME TEST FAILED"); sys.exit(0 if ok else 1)
