import importlib.util, json, subprocess, tempfile, os
from pathlib import Path
script = Path(__file__).resolve().parents[1] / "skills" / "unblock" / "scripts" / "children_health.py"
def test_health_script_runs():
    with tempfile.TemporaryDirectory() as t:
        os.makedirs(os.path.join(t, "agents", "kid"))
        open(os.path.join(t, "agents.jsonl"), "w").write(json.dumps({"name":"kid","status":"stopped","parent":"me","next_wake_at":None})+"\n")
        json.dump({"turn":3,"ctx_pct":42.0}, open(os.path.join(t, "agents","kid","meta.json"),"w"))
        out = subprocess.check_output(["python3", str(script), t, "me"], text=True)
        assert "kid" in out and "STUCK" in out
def test_skill_has_no_secrets():
    import re
    text = (Path(__file__).resolve().parents[1] / "skills" / "unblock" / "SKILL.md").read_text()
    assert not re.search(r"(AKIA|ghp_|sail_ph_|sk-[A-Za-z0-9]{20})", text)
