"""No personal field reaches a log line or a span (lab 3.2)."""

from __future__ import annotations

import json
import re

from conftest import HEALTH_OUT, MOTOR, make_client

NATIONAL_ID = re.compile(r"(?<!\d)[12]\d{9}(?!\d)")
MOBILE = re.compile(r"(?<!\d)05\d{8}(?!\d)")

# Ids made at random by the service or the tracer: hex strings that hold no claim data, but now and
# then hold ten digits in a row that look like a national id. They are left out of the search.
GENERATED_IDS = {"trace_id", "span_id", "parent_id", "request_id"}
RANDOM_HEX = re.compile(r"[0-9a-f]{16}|[0-9a-f]{32}")


def data_values(path) -> str:
    """Every value of every JSON line in the file, except the random ids above, one per line."""
    out: list[str] = []

    def walk(value, key=None):
        if isinstance(value, dict):
            for k, v in value.items():
                walk(v, k)
        elif isinstance(value, list):
            for v in value:
                walk(v, key)
        elif not (key in GENERATED_IDS and isinstance(value, str) and RANDOM_HEX.fullmatch(value)):
            out.append(str(value))

    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    walk(json.loads(line))
                except json.JSONDecodeError:
                    out.append(line)  # a line that is not JSON is searched whole
    return "\n".join(out)


def test_logs_and_traces_carry_no_personal_field(tmp_path):
    log, spans = tmp_path / "service.log", tmp_path / "spans.jsonl"
    with make_client(log_file=str(log), trace_file=str(spans)) as c:
        c.post("/v1/triage", json=MOTOR, headers={"X-Request-ID": "rid-1"})
        c.post("/v1/triage", json={**MOTOR, "amount_sar": -1})
        c.post("/v1/triage", json=HEALTH_OUT)
    text = data_values(log) + "\n" + data_values(spans)
    assert "M-0412" not in text
    assert not NATIONAL_ID.search(text), NATIONAL_ID.search(text)
    assert not MOBILE.search(text), MOBILE.search(text)


def test_every_log_line_is_json_with_a_request_id(tmp_path):
    log = tmp_path / "service.log"
    with make_client(log_file=str(log)) as c:
        c.post("/v1/triage", json=MOTOR, headers={"X-Request-ID": "rid-2"})
    lines = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines() if x.strip()]
    mine = [x for x in lines if x.get("request_id") == "rid-2"]
    assert {x["event"] for x in mine} >= {"triage", "request"}


def test_a_new_request_id_reaches_the_log_unchanged(tmp_path, monkeypatch):
    """An id the redaction would rewrite is drawn again, so the log matches the X-Request-ID header."""
    from types import SimpleNamespace

    from claims_service import logs

    draws = iter(["ab2907347127ef01" + "0" * 16,   # ten digits from 2: looks like a national id
                  "f0512345678abcde" + "0" * 16,   # 05 and eight digits: looks like a mobile number
                  "abcdef0123abcdef" + "0" * 16])
    monkeypatch.setattr(logs, "uuid", SimpleNamespace(uuid4=lambda: SimpleNamespace(hex=next(draws))))
    log = tmp_path / "service.log"
    with make_client(log_file=str(log)) as c:
        rid = c.post("/v1/triage", json=MOTOR).headers["X-Request-ID"]
    assert rid == "abcdef0123abcdef"
    lines = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines() if x.strip()]
    assert {x["request_id"] for x in lines if "request_id" in x} == {rid}
    assert {x["event"] for x in lines if x.get("request_id") == rid} >= {"triage", "request"}


def test_the_slow_step_has_its_own_span(tmp_path):
    spans = tmp_path / "spans.jsonl"
    with make_client(trace_file=str(spans), lookup_ms=40.0) as c:
        c.post("/v1/triage", json=HEALTH_OUT, headers={"X-Request-ID": "rid-3"})
    rows = [json.loads(x) for x in spans.read_text(encoding="utf-8").splitlines()]
    names = {r["name"] for r in rows}
    assert {"triage", "policy_lookup", "predict"} <= names
    lookup = next(r for r in rows if r["name"] == "policy_lookup")
    assert lookup["duration_ms"] >= 40
