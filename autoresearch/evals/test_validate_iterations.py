import importlib.util, json
from pathlib import Path
spec = importlib.util.spec_from_file_location("v", Path(__file__).resolve().parents[1] / "scripts" / "validate_iterations.py")
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
GOOD = json.dumps({"ts":"2026-01-01T00:00:00Z","effort":"demo","skill":"x","version":"0.1.0","commit":"abc1234","what_changed":"tweak","metric_before":0.5,"metric_after":0.6,"unit":"pass_rate","n":10,"cost_usd":0.01,"wall_s":12,"kept":True,"evidence":"gs://x/y"})
def test_good(): assert v.validate([GOOD]) == []
def test_missing(): assert any("missing commit" in e for e in v.validate([json.dumps({**json.loads(GOOD), "commit": ""})]))
def test_kept_type(): assert any("kept" in e for e in v.validate([json.dumps({**json.loads(GOOD), "kept": "yes"})]))
def test_dup(): assert any("duplicate" in e for e in v.validate([GOOD, GOOD]))
