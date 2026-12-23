import importlib.util, json
from pathlib import Path
spec = importlib.util.spec_from_file_location("v", Path(__file__).resolve().parents[1] / "scripts" / "validate_iterations.py")
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
GOOD = json.dumps({"ts":"2026-01-01T00:00:00Z","effort":"demo","optimizer":None,"skill":{"name":"x","version":"0.1.0","repo":"getnib/private-plugins","commit":"abc1234"},"code":[{"repo":"getnib/nib","version":"0.2.15","commit":"abc1234"}],"orchestration":{"repo":"getnib/nib-orchestration","commit":"abc1234"},"eval_harness":{"repo":"getnib/nib","commit":"abc1234"},"model":"deepseek-ai/DeepSeek-V4.1-Flash-1214","served_model":"deepseek-ai/DeepSeek-V4.1-Flash-1214","advisors":[],"config":{"flags":"","max_turns":40},"prompt":{"version":"v1"},"inputs":{"dataset":"dev8","version":"2026-12-18"},"metric_before":0.5,"metric_after":0.6,"unit":"pass_rate","n":10,"cost_usd":0.01,"wall_s":12,"transcript":"gs://x/transcript.jsonl","what_changed":"tweak","kept":True,"evidence":"gs://x/y"})
def test_good(): assert v.validate([GOOD]) == []
def test_missing(): assert any("missing" in e for e in v.validate([json.dumps({**json.loads(GOOD), "transcript": ""})]))
def test_bad_code(): assert any("code must" in e for e in v.validate([json.dumps({**json.loads(GOOD), "code": []})]))
def test_kept_type(): assert any("kept" in e for e in v.validate([json.dumps({**json.loads(GOOD), "kept": "yes"})]))
def test_dup(): assert any("duplicate" in e for e in v.validate([GOOD, GOOD]))
