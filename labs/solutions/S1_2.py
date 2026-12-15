"""Solution of lab 1.2: two versions in the registry, an overwrite refused, aliases, loading by version."""

import hashlib

from common import WS, check, expect_fail, fresh, say, sh, uv

lab = fresh("1.2")
expect_fail("1.2")
data_hash = hashlib.sha256((WS / "data" / "claims.csv").read_bytes()).hexdigest()
for v in ("1.0.0", "1.1.0"):
    out = uv(lab, "python", "-m", "claims_service.registry", "register", "--name", "triage", "--version", v, "--from", f"models/triage-{v}",
             "--tag", f"data_sha256={data_hash}", "--tag", "trained_by=claims data scientist", "--tag", f"source=notebook/train_triage.py ({'logistic regression' if v == '1.0.0' else 'gradient boosting'})")
    print(out)
say("a registered version never changes")
code, out = sh(["uv", "run", "--quiet", "python", "-m", "claims_service.registry", "register", "--name", "triage", "--version", "1.0.0", "--from", "models/triage-1.1.0"], lab, check=False)
print(out)
assert code == 1 and "already registered" in out
uv(lab, "python", "-m", "claims_service.registry", "alias", "--name", "triage", "--alias", "champion", "--version", "1.0.0")
uv(lab, "python", "-m", "claims_service.registry", "alias", "--name", "triage", "--alias", "challenger", "--version", "1.1.0")
for ref in ("1.1.0", "champion", "challenger"):
    out = uv(lab, "python", "-m", "claims_service.registry", "load", "--name", "triage", "--ref", ref)
    print(out)
    assert "10 of 10" in out
check("1.2")
