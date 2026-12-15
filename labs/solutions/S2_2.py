"""Solution of lab 2.2: scan the dependencies, fix the critical finding, take the key out of the code."""

import os
import re

from common import check, expect_fail, fresh, restore, say, sh, write


def scan() -> tuple[int, str]:
    return sh(["uv", "run", "--quiet", "pip-audit", "-r", "runs/requirements-audit.txt", "--no-deps", "--disable-pip"], lab, check=False, timeout=600)


lab = fresh("2.2")
(lab / "runs").mkdir(exist_ok=True)
say("scan the dependencies as supplied")
sh(["uv", "export", "--no-dev", "--no-hashes", "--frozen", "--quiet", "-o", "runs/requirements-audit.txt"], lab)
code, out = scan()
if not re.search(r"\bFound \d+ known vulnerabilit|No known vulnerabilities found", out):
    say("pip-audit could not reach its advisory service, so nothing was scanned: ask OSV instead")
    print(out.strip().splitlines()[-1] if out.strip() else "(no output)")
    os.environ["PIP_AUDIT_VULNERABILITY_SERVICE"] = "osv"  # pip-audit reads it, here and in the lab's check
    code, out = scan()
print("\n".join(x for x in out.splitlines() if "h11" in x or "Found" in x))
assert code != 0 and re.search(r"\bFound \d+ known vulnerabilit", out) and "h11" in out, "the supplied lock should carry the vulnerable h11"
expect_fail("2.2")
say("raise h11 to a fixed version and lock again")
restore(lab, "pyproject.toml", "uv.lock", "src/claims_service/settings.py")
say("the key leaves the code and the image: it is read from configuration")
supplied = (lab / "supplied" / "Dockerfile").read_text(encoding="utf-8")
supplied = supplied.replace("ENV CLAIMS_LOOKUP_KEY=claims-lookup-key-for-the-labs-only CLAIMS_MODEL_DIR=", "# The key is given at run time (docker run -e CLAIMS_LOOKUP_KEY or a Secret), never in the image.\nENV CLAIMS_MODEL_DIR=")
write(lab, "supplied/Dockerfile", supplied)
write(lab, "secrets/lookup.key", "claims-lookup-key-for-the-labs-only\n")
code, out = sh(["uv", "run", "--quiet", "../lab.py", "check", "2.2"], lab, check=False)
if "could not reach its advisory service" in out and os.environ.get("PIP_AUDIT_VULNERABILITY_SERVICE") != "osv":
    print("\n".join(x for x in out.splitlines() if "advisory service" in x))
    say("the check scanned nothing, which is not a finding: run it again with OSV, as its message says")
    os.environ["PIP_AUDIT_VULNERABILITY_SERVICE"] = "osv"
    check("2.2")
else:
    print(out)
    assert code == 0 and out.rstrip().endswith("PASS"), "lab 2.2: the check did not pass"
    say("lab 2.2: PASS")
say("check yourself: which readers see a change made after the service started?")
code, out = sh(["uv", "run", "--quiet", "python", "tools/settings_binding.py"], lab)
print(out)
lines = out.splitlines()
held = next(x for x in lines if "same Settings object" in x)
fresh_read = next(x for x in lines if "settings.load() called again" in x)
assert "lookup_ms=120.0" in held and "key-version-1" in held, "the Settings built at start should keep the old values"
assert "lookup_ms=300.0" in fresh_read and "key-version-2" in fresh_read, "a new load should see the new values"
assert not (lab / "runs" / "binding").exists(), "the script should remove its files"
say("bound at start-up: a change reaches the triage model only in a new process")
