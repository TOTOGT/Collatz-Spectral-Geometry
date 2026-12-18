#!/usr/bin/env python3
"""Regression tests for phat/check_slu.py. The fixture holds records the checker must REJECT (including the unsupported status COMPUTED that was once
rejected for real) and a sample it must ACCEPT. Run: python3 phat/test_check_slu.py"""
import subprocess, sys, os
here=os.path.dirname(os.path.abspath(__file__))
def run(f): 
    r=subprocess.run([sys.executable,os.path.join(here,"check_slu.py"),"--only",os.path.join(here,"tests",f)],capture_output=True,text=True); return r.returncode,r.stdout
rc,out=run("regression-rejected-computed.jsonl")
assert rc==1, out
assert out.count("mathematical_validity='COMPUTED' not in allowed set")==2, out
assert "COMPILED_NO_AXIOM_AUDIT requires compile_receipt" in out, out
assert "computational_evidence needs" in out, out
rc,out=run("good-sample.jsonl")
assert rc==0, out
print("check_slu regression tests passed (4 rejections expected and observed, 1 acceptance)")
