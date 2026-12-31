import json, subprocess, sys, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def run(*a): return subprocess.run([sys.executable,*a],capture_output=True,text=True)
def test_validate_beats():
    r=run(f"{ROOT}/python/validate_beats.py",f"{ROOT}/examples/sample-60s/beat-table.json")
    assert "PASS" in r.stdout, r.stdout
def test_expressions():
    r=run(f"{ROOT}/python/check_expressions.py",f"{ROOT}/examples/sample-60s/beat-table.json",f"{ROOT}/assets/expressions/registry.json")
    assert "PASS" in r.stdout, r.stdout
def test_error_registry():
    r=run(f"{ROOT}/python/check_error_registry.py")
    assert "learned error rules" in r.stdout
if __name__=="__main__":
    test_validate_beats(); test_expressions(); test_error_registry(); print("3 tests PASS")
