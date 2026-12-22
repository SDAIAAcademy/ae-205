---
course: "Deploying AI Services: Containers, Serving and Monitoring"
code: "AE-205"
version: "2027.6.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-205/"
---

# Deploying AI Services: Containers, Serving and Monitoring

Take a trained model from a notebook to a versioned, containerised, monitored service, size it against a latency objective, and release and roll it back on evidence

Participants take two trained models from a notebook to a monitored service. For a fictional cooperative insurer they package a claims-triage classifier and a similar-claims embedding model with pinned dependencies, register model versions with their files in an artifact store, serve them behind a versioned API with input validation and choose online, batch, streaming or asynchronous serving, build, scan and pin a container image by digest, run it on a single-node local cluster from manifests kept as code with health checks, restart and rolling-update settings, add metrics, an SLI and SLO, saturation signals, structured logs, a capture log and traces, load-test and size the service, release a new version by canary and roll it back, and tell data drift from concept drift in a replayed stream of claims.

- **Audience:** Practitioners. Graduates and early-career developers who have completed the FN courses or passed the placement test, and software engineers moving into AI work.
- **Prerequisites:** FN-102 Command Line, Git and Reproducible Projects; AE-201 Machine Learning Foundations and Model Evaluation; AE-204 Software Engineering and Integration for AI Services; Runs commands in a Linux shell; Has trained a model and saved it to a file
- **Case study:** A cooperative insurer: The case organisation is a fictional cooperative insurer whose claims team wants two notebook models in service: the triage model, which sorts each new motor, health or property claim, and the similar-claims model, which finds similar past claims for an adjuster. Every lab works on 50,000 synthetic claims made by a seeded generator, the models the kit trains on a laptop processor, and four weeks of replayed claims with drift injected from the third week; the personal fields in the data are invented and regions carry coded labels.

## Outcomes

- LO1 (Awareness): Explain the path from a trained model to a served prediction, naming the artefact, image, registry, runtime, endpoint and monitor at each step, given the claims service they build and run in Labs 1.1 to 3.1
- LO2 (Applied): Prepare a model artefact with pinned dependencies, a version, an input and output signature and a reproducible build, given a trained model and its training script
- LO3 (Applied): Implement a versioned prediction API with input validation, typed errors and separate health and readiness checks, and choose online, batch, streaming or asynchronous serving for a use case, given the registered model and an API contract
- LO4 (Applied): Configure a container image for the service, pin it by digest, scan it for vulnerabilities and run it from manifests kept as code, with resource limits, probes, restart and rolling-update settings, on a single-node cluster, given the service code and a base image
- LO5 (Applied): Implement metrics, structured logs and traces for the service, a dashboard for latency percentiles, error rate and prediction distribution, and state its latency SLI and SLO, its saturation signals and what a capture log keeps, given the running service and a load generator
- LO6 (Applied): Measure latency and throughput under load, screen configurations by the latency objective and size workers and replicas with headroom and a spare at the lowest cost, given a target request rate and a 95th-percentile latency objective set by the insurer, on laptop CPUs
- LO7 (Performance): Deliver a new model version by canary release, decide on promotion or rollback from monitored metrics and tell data drift from concept drift in replayed traffic, given two model versions, four weeks of replayed claims with injected drift and written rollback criteria

## Day 1: Package and serve

From a notebook pickle to a versioned API that checks its inputs and says when it is ready

#### [day1#title] Package and serve

*SDAIA Academy · Deploying AI Services: Containers, Serving and Monitoring*

Day 1: From a notebook pickle to a versioned API that checks its inputs and says when it is ready

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-205

#### [day1#agenda] Package and serve

*Today*

- **Session 1 · From notebook to artefact**: The path from a trained model to a served prediction, serialisation formats, signatures, pins and the decision logic that hides in a notebook
- **Session 2 · A registry for model versions**: Immutable versions with metrics, tags and lineage, files in an artifact store, aliases, and loading by version
- **Session 3 · A prediction API with a contract**: Online, batch, streaming and asynchronous prediction, a contract written first, validation, typed errors and a version in the path
- **Session 4 · Health, readiness and warm-up**: Liveness and readiness as two questions, loading and warming the model at start, and what a service does when its model file is missing

#### [day1#course-map] The course at a glance

*Deploying AI Services: Containers, Serving and Monitoring*

#### [day1#meet-insurer] A cooperative insurer's claims team wants two notebook models in service

*The case study*

- **The triage model.** Every new motor, health or property claim gets fast track, standard or investigate.
- **The similar-claims model.** An adjuster describes a claim and gets the five most similar past claims.

- **Head of claims operations**: sets the speed target; decides when to undo a release
- **Data scientist**: trained both models
- **On-call platform engineer**: keeps the service running
- **Data protection officer**: signs where personal data may go
- **You**: put the models in service

### Session 1: From notebook to artefact

#### [day1#s1] From notebook to artefact

*Session 1*

- Name the artefact, image, registry, runtime, endpoint and monitor on a deployment path
- Convert a notebook pickle into an artefact with a signature, pins and its decision rule
- Prove an artefact by reloading it in a clean environment against reference predictions

Course map: Day 1 of 4, session 1 of 4

#### [day1#course-assumes] Four ideas this course builds on

*Refresher*

- A lock file records the exact version of every package a project installs; fixing one exact version is **pinning**.
- A **hash** such as sha256 is a file's short fingerprint: change one byte and it changes.
- An API's **contract** fixes what callers send and receive; status codes say success (2xx), caller error (4xx) or service fault (5xx).
- To roll back is to put the previous version back in service when a new one misbehaves.

#### [day1#path-to-prediction] Six things stand between a trained model and a served prediction

*The path*

1. **Artefact** the model, its inputs and outputs, its versions
2. **Registry** every version, by name, with its evidence
3. **Image** code, libraries and model, packed together
4. **Runtime** machines that run copies and restart them
5. **Endpoint** a versioned API
6. **Monitor** measures every answer

Today: artefact, registry and endpoint. Day 2: image and runtime. Days 3 and 4: the monitor.

#### [day1#the-handover] A notebook hand-over is a pickle, a script and a number

*What you are given*

- **The data scientist hands over.**
  - `triage_notebook.pkl`, the fitted model
  - `train_triage.py`, the notebook as a script
  - a score of 0.728 on 10,000 held-out claims
- **Nobody wrote down.**
  - which library versions load it
  - which inputs and types it expects
  - what the claims team does with the probabilities

> **What goes wrong.** The model "works on my machine" because the machine is the missing documentation.

#### [day1#serialisation-formats] A model file is either data or a program

*Model file formats*

| Format | What loading does | Other languages | Use it for |
| --- | --- | --- | --- |
| pickle, joblib | imports and calls whatever the file names | no | files you made yourself, once |
| skops | rebuilds only types on a trusted list | no | scikit-learn models you share |
| ONNX | reads a graph of operators | yes | serving outside Python |
| framework formats | weights plus a known architecture | within the framework | deep learning models |

#### [day1#pickle-is-code] Read what a pickle imports before you load it

*Before loading*

```bash
# file: terminal
$ uv run python -m pickletools ../notebook/triage_notebook.pkl | grep sklearn
sklearn.feature_extraction._dict_vectorizer
sklearn.linear_model._logistic
sklearn.pipeline
sklearn.preprocessing._data
```

> **Load a pickle once,** from a trusted source, and save it in a safer format.

> **skops names each type it does not trust;** the loader accepts reviewed types by name.

#### [day1#hidden-decision-rule] The pickle alone, against the notebook's ten predictions

*Pickle against notebook*

**8 / 10** predictions matched by the pickle alone

```python
# file: notebook/train_triage.py · cell 14
INVESTIGATE_AT = 0.30

def label_from(proba):
    if proba["investigate"] >= INVESTIGATE_AT:
        return "investigate"
    return max(proba, key=proba.get)
```

CLM-041177: investigate 0.42, standard 0.57: the notebook says investigate, the pickle standard.

The rule that turns probabilities into a label is the decision rule: part of the model.

#### [day1#artefact-folder] Four files, each the answer to a question someone will ask

*What the artefact holds*

- **model.skops.** What computes the probabilities? Saved so that loading runs no code.
- **signature.json.** What goes in and comes out? Ten input fields with types, three labels out.
- **metadata.json.** Which version, which data, which decision rule, which sha256, which ten reference predictions?
- **requirements.txt.** Which exact library versions load it? Six lines with `==`.

#### [day1#pins-not-lock] The project's lock file and the artefact's pins answer different questions

*Two lists of versions*

- **uv.lock.** Every package of the project, for every platform: rebuilds its whole environment.
- **requirements.txt of the artefact.** The six libraries that load this file, at the versions that wrote it: `scikit-learn==1.9.1`, `numpy==2.5.4`, `skops==0.16.0` and three more.

> **Proof, not belief.** An environment with only the pins must reproduce the ten reference predictions.

#### [day1#clean-reload] A clean environment holds the pins and nothing else

*A reproducible build*

```bash
# file: terminal
$ uv run --isolated --no-project --with-requirements artefacts/triage-1.0.0/requirements.txt \
    python tools/check_reload.py artefacts/triage-1.0.0
```

```text
# file: output
triage 1.0.0 loaded with pinned versions; 10 of 10 reference predictions match
  ok CLM-047849  expected investigate  got investigate
  ...
```

#### [day1#check-artefact] What is missing from this artefact?

*Checkpoint*

**Question:** A churn model is exported as model.skops, signature.json and requirements.txt with exact pins. A clean environment reproduces 7 of 10 reference predictions. The notebook called the top 5% at risk. What is missing?

- A. A safer format than skops
- B. Looser pins, so that the newest versions install
- C. The decision rule: the top-5% cut-off that turned scores into labels
- D. Twenty reference predictions instead of ten

#### [day1#lab-1-1] Export the triage model as an artefact

Lab 1.1 · 25 min

Export the claims-triage model with its signature and pinned dependencies and reload it in a clean environment, reproducing ten reference predictions.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D1_1_export_artefact.html)

- [ ] Build the workspace and open lab 1.1 (4 min)
- [ ] Load the notebook pickle and read what it needs (5 min)
- [ ] Export with a signature, pins and the decision rule (8 min)
- [ ] Reload in a clean environment; match ten predictions (6 min)
- [ ] Check (2 min)
- [ ] ✱ Stretch: Open the pickle with pickletools and list the imports it would run on load

### Session 2: A registry for model versions

#### [day1#s2] A registry for model versions

*Session 2*

- Register a model version with metrics, a data hash and a commit
- Explain why a registered version, and its file in the artifact store, never change
- Load a model by version and by alias and say when to use each

Course map: Day 1 of 4, session 2 of 4

#### [day1#why-registry] A registry answers "which model gave this answer?" in one lookup

*Why a registry*

- An adjuster disputes a triage: which version scored that claim, trained on which data?
- A new version misbehaves: what changed since the last one?
- An auditor asks for the model that ran in March: can you load it today?

> **What goes wrong.** A shared folder called `final_v2_really` answers none of these.

#### [day1#versions-never-change] A registered version never changes

*One name, one file*

```bash
# file: terminal
$ uv run python -m claims_service.registry register --name triage --version 1.0.0 --from models/triage-1.1.0
```

```text
# file: output
refused: triage 1.0.0 is already registered and versions never change:
register triage with a new version
```

Release logs and incident notes say "triage 1.0.0". If that name could change files, none could be checked.

#### [day1#what-a-version-carries] A version carries its evidence and where it came from

*Evidence*

> **Recap.** Recall: the share of a label's real cases found. Macro F1: the F1 score, balancing recall and false alarms, averaged over labels.

| Field | Triage 1.0.0 | Answers |
| --- | --- | --- |
| sha256 of the model file | `ee8e2221b179…` | is this the registered file? |
| metrics | macro F1 0.728, investigate recall 0.746 | how good was it when registered? |
| tag data_sha256 | hash of `claims.csv` | which data trained it? |
| tag source | `notebook/train_triage.py` | which code made it? |

#### [day1#artifact-store] The registry records each version; where do its files live?

*Where the files live*

- In an artifact store: one folder per version; in production, an object store bucket
- The registry record holds the file's place in the store and its sha256
- Not in Git: a 2.5 MB model per retraining makes every clone carry all old models

```json
// file: registry/registry.json (excerpt)
"1.1.0": {
  "path": "store/triage/1.1.0",
  "sha256": "…",
  "metrics": {"macro_f1": 0.735}
}
```

> **Check on every load.** The loader refuses a file whose hash differs from the record.

#### [day1#two-versions] 1.0.0 and 1.1.0 on the same held-out claims

*The two supplied versions*

| Item | Value |
| --- | --- |
| 1.0.0 macro F1 | 0.728 |
| 1.1.0 macro F1 | 0.735 |
| 1.0.0 investigate recall | 0.746 |
| 1.1.0 investigate recall | 0.747 |

> **Better, but only just.** A gap this small on one held-out set does not justify a release; Day 4's live test does.

#### [day1#aliases] An alias is a name that moves between versions; a version does not move

*Names that move*

- **triage@champion → 1.0.0.** Champion: the version in service. Moving it changes what every reader loads, with no deployment.
- **triage 1.0.0.** Always the same file. A rollback changes one line of the manifest, the file that says what runs.

> **The insurer's rule.** Production names a version; test environments and the weekly re-scoring may follow `champion`.

#### [day1#registry-tools] Folder registry, MLflow and git tags share one model

*The same ideas, other tools*

| Idea | The labs | MLflow | Git repository of artefacts |
| --- | --- | --- | --- |
| A model | `--name triage` | registered model | a folder |
| A version | `--version 1.0.0` | model version | an annotated tag |
| Evidence | metrics, tags | run metrics, tags | files in the commit |
| A pointer that moves | alias | alias | a branch or an aliases file |

#### [day1#lineage] From one prediction back to the data, in four hops

*Back to the data*

1. **A response** `"model": {"version": "1.0.0"}`
2. **The registry** triage 1.0.0, sha256
3. **The tags** data_sha256, source
4. **The data** `claims.csv`, first 40,000 rows

That chain is the prediction's lineage. Every response names its version, so the first hop is always there.

#### [day1#check-registry] Retrained on one more month

*Checkpoint*

**Question:** The data scientist retrains the triage model 1.0.0 with the same code on one more month of claims. Production names triage 1.0.0 in its manifest. What should be registered?

- A. A new version, 1.0.1 or 1.1.0, with the new data hash, while production keeps 1.0.0
- B. The new file as 1.0.0, so production picks it up
- C. Nothing: the code did not change
- D. Move the champion alias to the new file

#### [day1#lab-1-2] Register two versions

Lab 1.2 · 25 min

Register two supplied model versions with metrics and tags and load one by version.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D1_2_registry.html)

- [ ] Read the two supplied artefacts and their metrics (4 min)
- [ ] Register 1.0.0 and 1.1.0 with tags and a data hash (8 min)
- [ ] Try to overwrite 1.0.0 and read the refusal (3 min)
- [ ] Set the champion alias; load by version and by alias (7 min)
- [ ] Check (3 min)
- [ ] ✱ Stretch: Write the same two registrations as MLflow calls, or as git tags on an artefact repository

### Session 3: A prediction API with a contract

#### [day1#s3] A prediction API with a contract

*Session 3*

- Choose online, batch, streaming or asynchronous prediction for a use case
- Validate a request against a written contract before the model sees it
- Return typed errors that a caller can act on

Course map: Day 1 of 4, session 3 of 4

#### [day1#serving-patterns] How the caller gets its answer decides how a model is served

*Serving patterns*

| Pattern | The caller | At the insurer | What matters |
| --- | --- | --- | --- |
| Online | waits for the answer | label each claim as it is filed | latency, availability |
| Batch | reads the results later | re-score open claims every night | throughput, cost, completeness |
| Streaming | an event arrives, a result is published | score each claim update as an event | ordering, backlog, duplicates |
| Asynchronous | submits a job, collects the result later | compare 5,000 claims with past claims | a job id, a queue, a result store |

#### [day1#async-endpoint] A job that outlives the gateway's 60-second limit is deployed as four parts

*Long jobs*

> **Recap.** A long job gets a **job id** at once; a durable **queue** holds it until a process is free.

1. **1 · Front end** `POST /v1/similar-jobs` answers 202 with a job id
2. **2 · Queue** durable; its depth is the backlog
3. **3 · Workers** processes that take jobs, scaled on queue depth
4. **4 · Result store** claim ids only, kept for a stated time

#### [day1#contract-first] Write the contract before the code, and test the code against it

*Contract first*

```markdown
<!-- file: CONTRACT.md (excerpt) -->
| amount_sar        | number  | over 0, up to 5,000,000 |
| vehicle_age_years | integer | 0 to 60; motor: needed  |
| in_network        | boolean | health: needed          |
| member            | object  | never sent to the model,
                                never logged            |
```

- Agreed with the claims system's team, who build against it
- Every rule becomes a test in `tests/test_contract.py`
- A change that breaks a caller needs a new path version

#### [day1#validate-before-model] Every field is checked before the model sees it

*Input validation*

```python
# file: src/claims_service/schemas.py
class Claim(BaseModel):
    model_config = ConfigDict(extra="forbid")
    line: Literal["motor", "health", "property"]
    amount_sar: float = Field(gt=0, le=5_000_000)
    vehicle_age_years: int | None = Field(default=None, ge=0, le=60)

    @model_validator(mode="after")
    def by_line(self):
        if self.line == "motor" and self.vehicle_age_years is None:
            raise ValueError("a motor claim needs vehicle_age_years")
        return self
```

#### [day1#typed-errors] A caller switches on the error's type, never on its text

*Error types*

| type | status | The caller |
| --- | --- | --- |
| `validation-error` | 422 | fixes the claim; never retries it as it is |
| `model-unavailable` | 503 | retries later, or sends the claim to manual triage |
| `dependency-failed` | 502 | does not retry; the team fixes it |
| `prediction-failed` | 500 | reports the request id |

> **What goes wrong.** A 200 with `"error": "bad input"` in the body: every dashboard counts it as a success.

#### [day1#problem-details] One shape for every error: RFC 9457

*Problem details*

```json
// file: 422 · application/problem+json
{
  "type": "urn:claims:problem:validation-error",
  "title": "The claim does not match the contract",
  "status": 422,
  "detail": "1 field(s) failed validation",
  "instance": "/v1/triage",
  "errors": [{"field": "line", "message": "Input should be 'motor', 'health' or 'property'"}],
  "request_id": "3f1c9a0d7e2b4c55"
}
```

#### [day1#versioned-path] The path carries the contract's version; the body carries the model's

*Versions in two places*

- **/v1/triage.** Changes only when the contract breaks a caller. `/v2/` runs beside `/v1/` until every caller moves.
- **"model": {"version": "1.1.0"}.** Changes with every release. The first hop of lineage, and the field Day 4 compares versions by.

#### [day1#personal-fields-dropped] The member's details are validated, then dropped before the model

*Personal data at the boundary*

1. **Request** claim + description + member
2. **Validated** national id: 10 digits, starts 1 or 2
3. **model_view()** the claim without member and text
4. **Triage model** ten fields

> **Recap.** **Data minimisation** keeps only the personal data a purpose needs: what the model never receives, no log can leak.

#### [day1#contract-tests] What sixteen contract tests check

*Testing the contract*

- valid motor and health claims, with the model version
- missing field, wrong type, out of range, unknown line, unknown field
- a motor claim without its vehicle age; a malformed national id
- a body that is not JSON; a request id on every response
- a model that fails to load: 503, `model-unavailable`

**0 → 16** passing, start to finish

#### [day1#check-contract] A claim with an extra field

*Checkpoint*

**Question:** The claims system starts sending "fraud_flag": true with some claims. The triage model's contract does not list the field. What should the service do?

- A. Ignore the field and triage the claim
- B. Pass it to the model as an eleventh feature
- C. Answer 500, prediction-failed
- D. Answer 422, validation-error, naming fraud_flag

#### [day1#lab-1-3] A versioned endpoint with a contract

Lab 1.3 · 25 min

Build a versioned prediction endpoint that validates inputs and returns typed errors, until the supplied contract tests pass.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D1_3_prediction_api.html)

- [ ] Run the contract tests against the naive endpoint (3 min)
- [ ] Write the request and response schemas (8 min)
- [ ] Return problem details for each error type (8 min)
- [ ] Pass all contract tests (4 min)
- [ ] Check (2 min)
- [ ] ✱ Stretch: Add a batch endpoint that takes up to 100 claims and reports errors per item

### Session 4: Health, readiness and warm-up

#### [day1#s4] Health, readiness and warm-up

*Session 4*

- Separate a liveness check from a readiness check
- Load and warm a model before the service accepts traffic
- Show the behaviour of each check when the model file fails to load

Course map: Day 1 of 4, session 4 of 4

#### [day1#two-questions] "Is it alive?" and "should it get traffic?" are two questions

*Two checks*

- **/livez.** Can the process answer at all? That is its liveness. If not, restart it. It never checks the model or a dependency.
- **/readyz.** Is the model loaded and checked? That is its readiness. If not, send no traffic here; do not restart.

> **What goes wrong.** One `/health` that says OK: traffic reaches a copy with no model, and every claim fails.

#### [day1#what-the-cluster-does] What happens when a check fails

*What each failure means*

A cluster, machines running copies of the service (each copy a pod), acts on both checks:

| Situation | /livez | /readyz | The cluster |
| --- | --- | --- | --- |
| Starting, model loading | 200 | 503 | waits; no traffic yet |
| Model file missing or altered | 200 | 503 | keeps it out of service; you read why |
| Process stuck | no answer | no answer | restarts it |
| Liveness that checks the model, file missing | 503 | 503 | restarts it, forever: a restart loop |

#### [day1#lazy-loading] Loading on the first request makes one caller pay for everyone

*Loading the model*

- **64 ms** to load and verify triage 1.0.0
- **97 ms** for its first prediction

- Load at start and verify the sha256; then one prediction before any traffic, a warm-up
- The warm-up is checked against the artefact's reference label
- Only then does `/readyz` say ready

#### [day1#lifespan-load] Load and warm in the lifespan, before the first request

*Loading at start*

```python
# file: src/claims_service/app.py · 1
@asynccontextmanager
async def lifespan(app: FastAPI):
    logs.configure(s.log_file)
    load_triage(app)        # load, verify sha256, warm up; never raises
    yield
```

```python
# file: src/claims_service/app.py · 2
def load_triage(app):
    try:
        model = artefact.load(s.model_dir)
        warm = model.predict([model.meta["reference"][0]["input"]])
        ...
        app.state.ready = True
    except Exception as e:
        app.state.load_error = str(e)   # alive, not ready, and says why
```

#### [day1#missing-model] The service, started with its model file missing

*A missing file*

- GET /livez: `200 {"status": "alive"}`
- GET /readyz: `503 urn:claims:problem:model-unavailable · no artefact at models/missing`
- POST /v1/triage: `503 urn:claims:problem:model-unavailable`
- tests: `tests/test_health.py: 5 passed`

#### [day1#time-to-ready] Where the time to ready goes

*Time to ready*

- On a laptop, the triage model took 11 to 22 seconds to get ready
- Of that, loading the model took under a tenth of a second
- The rest was Python importing libraries
- A cluster that gives up after five seconds would restart a healthy pod

#### [day1#check-health] Which check fails?

*Checkpoint*

**Question:** A new triage pod starts, but its model file was copied incompletely. The process is running and answers HTTP. What should /livez and /readyz answer?

- A. /livez 503, /readyz 503
- B. /livez 200, /readyz 503 with the reason
- C. /livez 200, /readyz 200, then 503 on each prediction
- D. /livez 503, /readyz 200

#### [day1#lab-1-4] Health and readiness checks

Lab 1.4 · 25 min

Add health and readiness checks and show how they differ when the model file is missing.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D1_4_health_readiness.html)

- [ ] See the old health check say OK with no model (4 min)
- [ ] Load and warm the model in the lifespan (7 min)
- [ ] Write /livez and /readyz (6 min)
- [ ] Test both with the model file missing (6 min)
- [ ] Check (2 min)
- [ ] ✱ Stretch: Make /readyz fail when the warm-up prediction disagrees with the artefact's reference prediction

#### [day1#wrap-up] Three things to keep from today

*Day 1 · wrap-up*

- **The rule is part of the model.** An artefact holds the file, signature, decision rule and pins, and proves itself on reference predictions.
- **Versions never change.** Every answer names its version; the registry links it to data, code and evidence.
- **The contract is tested.** Validation, typed errors, and two checks that say alive and ready separately.

#### [day1#next] Day 2: images on a cluster

*Next*

- Start Docker or Podman and check that `docker run hello-world` works
- Install kind, k3d or minikube and `kubectl`; setup notes: `labs/README.md`
- Lab 2.1's Dockerfile is written without AI help

## Day 2: Containers and a cluster

A small, scanned image pinned by digest, on a local cluster from manifests kept as code

#### [day2#title] Containers and a cluster

*SDAIA Academy · Deploying AI Services: Containers, Serving and Monitoring*

Day 2: A small, scanned image pinned by digest, on a local cluster from manifests kept as code

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-205

#### [day2#agenda] Containers and a cluster

*Today*

- **Session 1 · Small, reproducible, pinned images**: Layers and the build cache, multi-stage builds, slim bases, a non-root user, and shipping the digest that passed evaluation
- **Session 2 · Scanning and environment configuration**: What a scanner reports, fixes, secrets in image layers, and configuration that differs between staging and production
- **Session 3 · A local cluster from manifests as code**: Deployments, probes, limits, restart and rolling-update settings, manifests kept as code, and where a service may run
- **Session 4 · A second model with its own image**: An embedding model with its index in memory, a startup probe, its own deployment, and its own image when libraries conflict

### Session 1: Small, reproducible, pinned images

#### [day2#s1] Small, reproducible, pinned images

*Session 1*

- Read a container file and predict which layers a change rebuilds
- Write a multi-stage container file that installs from the lock file
- Measure image size and build time and explain the difference
- Deploy by the digest that passed evaluation, not by a tag

Course map: Day 2 of 4, session 1 of 4

#### [day2#what-an-image-is] A Dockerfile builds an image line by line

*Inside an image*

- Each `RUN`, `COPY` and `ADD` line adds a read-only layer: the files it changed
- `ENV`, `USER`, `CMD` and `EXPOSE` change only the **configuration**, readable by anyone who pulls it
- A running image is a container: the image plus a thin writable layer that dies with it

- **In the case study.** One image, `insurer/claims:1.0.0`, serves both models; `CLAIMS_SERVICE` picks one.

#### [day2#build-cache] Change a file, and every layer after the line that copied it is rebuilt

*The build cache*

```docker
// file: Dockerfile.naive
FROM python:3.12
WORKDIR /app
COPY . .
RUN pip install uv && uv sync
```

```docker
// file: Dockerfile · build stage
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project
COPY src ./src
RUN uv sync --frozen --no-dev
```

> **Order by how often things change.** The lock changes rarely, the code often: copy the lock first and the dependencies stay cached.

#### [day2#multi-stage] Build in one stage, ship only the result from a second

*Two stages*

1. **Stage 1 · build** slim base, uv, the lock, `uv sync --frozen --no-dev`
2. **COPY --from=build** `.venv`, `src`; then `models/`
3. **Stage 2 · runtime** a fresh slim base, user 10001, no uv, no caches

> **Takeaway.** That is a multi-stage build: what only the build needed stays in stage 1 and never ships.

#### [day2#base-and-user] A slim base and a non-root user cost nothing and remove a lot

*Two small lines*

- **python:3.12-slim.** The minimum Python needs. The full image adds compilers the service never uses, and their known flaws.
- **USER 10001.** A process that escapes the service has no root rights. The manifest enforces it with `runAsNonRoot`.

> **What goes wrong.** A tag like `python:3` or `latest` moves under you; the next slides pin the exact content.

#### [day2#dockerignore] What the build never sees cannot leak into the image

*The build context*

```text
# file: .dockerignore
.venv
.git
tests
notebook
runs
secrets
.env
```

- The build sends the folder to the builder; `.dockerignore` leaves paths out
- `.venv` is built for your laptop, not the image
- `secrets` and `.env`: a later `COPY .` would ship them

#### [day2#measure-image] Three numbers compare two container files

*Comparing two builds*

|  | Dockerfile.naive | Dockerfile (multi-stage) |
| --- | --- | --- |
| Image size (`docker image ls`) | your number | your number; the check asks under 500 MB |
| First build time | your number | your number |
| Rebuild after a one-line code change | reinstalls everything | only the code layers |
| Runs as | root | user 10001 |

#### [day2#tag-or-digest] A tag is a name anyone can move; a digest names the content itself

*Naming an image*

```bash
# file: terminal (illustration)
$ docker image ls --digests insurer/claims
TAG     DIGEST
1.1.0   sha256:4c1d07a9…   # built 2 March, evaluated
# 3 March: rebuilt after a base-image update
1.1.0   sha256:9b7e52f0…   # same tag, new content
```

- The digest is a sha256 of the image: change one byte in any layer and it changes
- A new build pushed under an old tag moves the tag
- `image: insurer/claims@sha256:4c1d…` runs exactly that content on every machine

#### [day2#ship-what-passed] Deploy the digest that passed evaluation, not a tag rebuilt since

*What passed is what ships*

1. **1 · Build once** record the digest
2. **2 · Evaluate it** tests and reference predictions
3. **3 · Release it** the manifest and the release log name the digest
4. **4 · Prove it** each pod runs the digest evaluated

> **What goes wrong.** A rebuild after the evaluation is a new image, to be evaluated again.

#### [day2#check-layers] What does this change rebuild?

*Checkpoint*

**Question:** A container file copies `pyproject.toml` and `uv.lock`, runs `uv sync --no-install-project`, copies `src`, and runs `uv sync` again. A colleague edits one function in `src/claims_service/app.py` and rebuilds. What runs again?

- A. Every line, from the base image down
- B. The copy of src and the second uv sync, which installs only the project
- C. The first uv sync, because the dependencies must be checked
- D. Nothing, because the dependencies did not change

#### [day2#lab-2-1] A multi-stage container file

Lab 2.1 · 25 min

Write a multi-stage container file and compare its size and build time with a naive one.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D2_1_multi_stage_image.html)

- [ ] Build the naive image; record size and time (5 min)
- [ ] Write the multi-stage file without AI help (10 min)
- [ ] Build it; record size, time and a rebuild after a code change (6 min)
- [ ] Check (4 min)
- [ ] ✱ Stretch: Pin the base image by digest and rebuild twice: do the two images have the same id?

### Session 2: Scanning and environment configuration

#### [day2#s2] Scanning and environment configuration

*Session 2*

- Read a vulnerability report and pick the finding to fix first
- Fix a finding by moving to a fixed version and scan again
- Move a secret out of an image into configuration the runtime supplies
- Compare the configuration of two environments to explain a difference in behaviour

Course map: Day 2 of 4, session 2 of 4

#### [day2#what-a-scanner-reads] A scanner matches what is installed against lists of known flaws

*Known flaws*

- **It reads.**
  - the system packages of the base image
  - the language packages, from a lock file
- **It compares with.**
  - published notices of flaws, each an advisory, naming affected and fixed versions
  - databases of them, such as OSV

> **A scan is a date.** Next month the same image can report more: advisories are published daily.

#### [day2#read-a-report] What a scan of the supplied lock reports

*Reading a report*

```bash
# file: terminal
$ uv run pip-audit -r runs/requirements-audit.txt --no-deps --disable-pip --aliases
Found 2 known vulnerabilities in 1 package
Name Version ID             Fix Versions Aliases
---- ------- -------------- ------------ -----------------------------------
h11  0.14.0  PYSEC-2026-348 0.16.0       GHSA-vqfr-h8mv-ghfj, CVE-2025-43859
h11  0.14.0  PYSEC-2026-348 0.16.0       GHSA-vqfr-h8mv-ghfj, CVE-2025-43859
```

- **h11** parses every HTTP request the triage model receives
- One advisory, listed twice, rated **critical**: lenient parsing lets one request hide another behind a proxy, **request smuggling**

#### [day2#fix-first] Fix the most severe finding that has a fix, then scan again

*Which finding first*

1. **1 · Sort** by severity and reachability
2. **2 · Fix** move to the fixed version: bound in pyproject, exact in the lock
3. **3 · Prove** rescan, run the tests, rebuild
4. **4 · Record** findings with no fix, with a date to look again

> **What goes wrong.** Suppressing a finding in the scanner makes the report clean and leaves the flaw running.

#### [day2#secret-in-layers] A key in an ENV line is readable by anyone who can pull the image

*Secrets*

```docker
// file: supplied/Dockerfile
ENV CLAIMS_LOOKUP_KEY=claims-lookup-key-for-the-labs-only \
    CLAIMS_MODEL_DIR=/app/models/triage-1.0.0
```

- `docker history --no-trunc` and `docker inspect` print it
- Deleting it in a later layer hides it, does not remove it
- Every pushed copy keeps it: **rotate** the key (issue a new one, revoke the old), then fix the file

> **Supply it at run time:** a variable, a mounted file or a cluster Secret.

#### [day2#config-from-env] The service reads its settings; the runtime decides them

*Configuration*

```python
# file: src/claims_service/settings.py
def _secret(name: str) -> str:
    """A secret comes from the environment, or from a file the runtime mounts."""
    if os.environ.get(name):
        return os.environ[name]
    path = Path(os.environ.get(name + "_FILE", "secrets/lookup.key"))
    return path.read_text(encoding="utf-8").strip() if path.is_file() else ""

lookup_key: str = field(default_factory=lambda: _secret("CLAIMS_LOOKUP_KEY"))
```

> **Same image in every environment;** only the configuration differs.

#### [day2#env-differences] When staging passes and production fails, compare the two configurations first

*Environments*

| Triage model 1.1.0 | Staging | Production |
| --- | --- | --- |
| Image | `insurer/claims@sha256:4c1d…` | `insurer/claims@sha256:4c1d…` |
| `CLAIMS_LOOKUP_MS` | 5: a stub | the policy system's real wait |
| Copies running | 1 | 3 |
| Lookup key | a test key | production's Secret |

- Same image: staging's stub hides production's real wait
- Each difference is a place where staging cannot speak for production

#### [day2#setting-not-applied] The file says 0.80; the fraud-review service still holds at 0.65

*Setting not applied*

```bash
# file: terminal
$ git log -1 --format='%ar  %s' -- review.env
40 minutes ago  Raise REVIEW_HOLD_SCORE to 0.80
$ docker compose ps review --format '{{.Service}}  {{.Status}}'
review  Up 3 days
$ docker compose exec review printenv REVIEW_HOLD_SCORE
0.65
```

- The hour after: **22.6%** of 1,840 claims held; at 0.80 it would be **5.7%**

> **Recap.** A variable set when a container is created keeps its value until the container is recreated: this one predates the edit.

- Fix: recreate the container; confirm `printenv` and the held share

#### [day2#check-scan] Which finding do you fix first?

*Checkpoint*

**Question:** A scan of the fraud-review image reports: high, in the HTTP parser, fixed in the next version; critical, in an image library never imported, no fix; medium, in the base image, fixed by a newer base. Where do you start?

- A. The critical one, because it is critical
- B. The medium one, because a new base is the easiest change
- C. Suppress all three and scan again next quarter
- D. The high one in the HTTP parser: it is reachable by every request and has a fix

#### [day2#lab-2-2] Scan, fix, configure

Lab 2.2 · 25 min

Scan a supplied image, fix one critical finding and move secrets out of the image into configuration.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D2_2_scan_and_config.html)

- [ ] Scan the supplied image and read the report (6 min)
- [ ] Fix the critical finding and scan again (7 min)
- [ ] Find the key in the image history (4 min)
- [ ] Read the key from configuration instead (5 min)
- [ ] Check (3 min)
- [ ] ✱ Stretch: Scan the multi-stage image of lab 2.1 and compare the counts by severity

### Session 3: A local cluster from manifests as code

#### [day2#s3] A local cluster from manifests as code

*Session 3*

- Deploy a service with probes and resource limits to a single-node cluster
- Diagnose a pod that does not become ready from its events
- Choose rolling-update and restart settings that keep capacity during a release or a crash
- Decide where each service may run from its data classification

Course map: Day 2 of 4, session 3 of 4

#### [day2#cluster-objects] You describe what should run; the cluster keeps it running

*A cluster in four objects*

- **Deployment.** How many identical pods, its replicas, of which image; it replaces pods that die.
- **Pod.** One running copy, with its limits and its probes: checks the cluster calls.
- **Service.** One stable address in front of the ready pods.
- **ConfigMap and Secret.** Settings and keys, as variables or files.

#### [day2#manifests-as-code] Infrastructure as code: the cluster and everything on it are files in the repository

*Files, not clicks*

```text
# file: the project
k8s/kind.yaml       the cluster itself
k8s/config.yaml     settings (a ConfigMap)
k8s/triage.yaml     Deployment and Service
k8s/similar.yaml    Deployment and Service
monitoring/         dashboard and alert rules
```

- A change is a reviewed commit, applied with `kubectl apply -f k8s/`
- The same files rebuild everything after a loss
- Cloud networks, clusters and buckets: OpenTofu or Terraform do the same

> **What goes wrong.** A night fix with `kubectl edit` is unreviewed, and the next apply undoes it.

#### [day2#probes] Three probes, three different actions

*Probes*

| Probe | The triage model asks | When it fails, the cluster |
| --- | --- | --- |
| readinessProbe | `/readyz` every 5 s | takes the pod out of the Service; does not restart it |
| livenessProbe | `/livez` every 10 s | restarts the container |
| startupProbe | `/readyz` every 2 s, up to 30 times | restarts the container after a minute; holds the other probes until it passes |

> **A slow start is not a dead process.** The startup probe gives the model time to load without loosening the liveness probe.

#### [day2#requests-limits] Resource requests place the pod; limits stop it from taking the whole machine

*Requests and limits*

```yaml
# file: k8s/triage.yaml
resources:
  requests: {cpu: 250m, memory: 256Mi}
  limits:   {cpu: "1", memory: 512Mi}
```

- A pod goes to a machine (a node) with room for its **requests**
- Over its **CPU limit**, a container is slowed down
- Over its **memory limit**, it is killed (`OOMKilled`) and restarted

> **What goes wrong.** No limits: one leaking pod takes the node. Limits below use: a restart loop.

#### [day2#pod-events] A pod that does not start says why in its events

*Reading pod events*

| Status or event | Usual cause | Look at |
| --- | --- | --- |
| ErrImagePull, ImagePullBackOff | the node cannot fetch the image: wrong tag, or `latest` with `Always` | the image name and the pull policy |
| CrashLoopBackOff | the process exits at start | `kubectl logs --previous` |
| Startup or readiness probe failed | running, not ready: the model did not load | the body of `/readyz` |
| OOMKilled | memory above the limit | the limit against a measurement |

#### [day2#rolling-update] A rolling update replaces pods one at a time, behind readiness

*Changing what runs*

1. **1 · New pod** maxSurge 1: one extra pod with the new image
2. **2 · Ready?** it joins the Service only when `/readyz` passes
3. **3 · Old pod out** maxUnavailable 0: capacity never drops

> **Takeaway.** A version that never becomes ready takes no traffic: the rollout stops and old pods keep serving.

#### [day2#rollout-capacity] Two settings decide how much capacity a rollout takes away

*Rolling-update settings*

| 4 replicas, each planned at 60 a second | Ready at the worst moment | Extra pods | Capacity during the rollout |
| --- | --- | --- | --- |
| maxUnavailable 25%, maxSurge 25% (the defaults) | 3 | 1 | 180 a second |
| maxUnavailable 1, maxSurge 0 | 3 | 0 | 180 a second |
| maxUnavailable 0, maxSurge 1 (the triage model) | 4 | 1 | 240 a second |

- maxUnavailable: pods that may be missing; maxSurge: extra pods that may start
- At a 200-a-second peak, the first two rows fall short in every release

#### [day2#restart-policy] A crashed container restarts after a growing wait; a spare replica covers the gap

*Restarts*

| restartPolicy | Restarts the container | Used for |
| --- | --- | --- |
| Always: the only value a Deployment allows | after any exit | services such as the triage model |
| OnFailure | only after an exit with an error | Jobs, such as a nightly batch |
| Never | never | a one-off task to inspect |

- Each restart waits longer: 10 s, 20 s, 40 s, up to 5 minutes: CrashLoopBackOff
- A restarting triage pod serves nothing for about 20 s
- One spare replica keeps the speed target while one pod is down

#### [day2#placement] The data each service holds decides where it may run

*Where it may run*

> **Recap.** The national **Data Classification Policy** gives data a classification level: Top Secret, Secret, Restricted or Public.

- Claims with personal and health details: the insurer classifies them **Restricted** and keeps them in the Kingdom
- A copy abroad is a **transfer** under the Personal Data Protection Law

- **The lab's table.** Per service: what it holds, its level, where it may run, who signs.

#### [day2#check-cluster] Why is this pod not ready?

*Checkpoint*

**Question:** A triage pod without a startup probe shows Running with 0/1 ready. Its events repeat "Readiness probe failed: HTTP probe failed with statuscode: 503". The pod has never restarted. What is the most likely cause?

- A. The model did not load, so /readyz answers model-unavailable
- B. The image tag cannot be pulled
- C. The memory limit is too low
- D. The liveness probe path is wrong

#### [day2#lab-2-3] Deploy to a local cluster

Lab 2.3 · 25 min

Deploy the supplied service image to a single-node cluster with probes and resource limits, and decide where each service may run.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D2_3_local_cluster.html)

- [ ] Create the cluster and load the image (5 min)
- [ ] Apply the supplied manifest; read why it fails (5 min)
- [ ] Add probes, limits and a pinned image (7 min)
- [ ] Fill the placement table for three services (5 min)
- [ ] Check (3 min)
- [ ] ✱ Stretch: Change the image tag and watch a rolling update replace the pods one at a time

### Session 4: A second model with its own image

#### [day2#s4] A second model with its own image

*Session 4*

- Serve a nearest-neighbour search behind a versioned endpoint
- Measure memory and time to ready for two models
- Decide whether two models share an image and a deployment

Course map: Day 2 of 4, session 4 of 4

#### [day2#meet-similar] The similar-claims model finds the past claims nearest to a description

*The second model*

> **Recap.** An **encoder** turns a text into a vector, a list of numbers, so that similar texts get nearby vectors.

1. **Description** "Windscreen cracked by a stone on the highway"
2. **Encoder** character n-grams, then 96 dimensions, unit length
3. **Index** 50,000 vectors in memory; dot product with each
4. **Answer** the k nearest: claim id, line, incident, score

#### [day2#index-in-memory] The index lives in memory, and loading it is the slow part

*What it costs*

- **19 MB** 50,000 × 96 float32 numbers
- **586 ms** Similar-claims load, against 60 ms for triage
- **+40 MiB** memory at ready, 223 against 184 MiB

Searching every vector is fine at this size; past a few million, an approximate index misses a few true neighbours to gain speed.

#### [day2#similar-contract] /v1/similar returns claims, not people

*The contract*

```json
// file: POST /v1/similar
{"description": "Windscreen cracked by a stone",
 "line": "motor", "k": 3}
```

```json
// file: 200
{"results": [
  {"claim_id": "CLM-…", "line": "motor",
   "incident": "windscreen", "score": 0.9}, …],
 "model": {"name": "similar", "version": "1.0.0"}}
```

> **Minimise at the source.** The index keeps claim id, line and incident type only: it cannot leak what it does not hold.

#### [day2#share-or-split] Two models, two deployments: they scale and age differently

*One deployment or two?*

|  | Triage model | Similar-claims model |
| --- | --- | --- |
| Memory limit | 512Mi | 768Mi |
| Startup probe budget | 2 s × 30 | 2 s × 60 |
| Scales with | new claims | adjusters' searches |
| Released when | the triage model changes | the encoder or the index changes |

#### [day2#image-per-model] Can one image hold two models saved with different scikit-learn versions?

*One image or two?*

- **Triage model 1.0.0.** Saved with today's scikit-learn, and pinned to it.
- **Similar-claims model 1.1.0 (planned).** Trained with a newer scikit-learn. One environment holds one version of a package.

- scikit-learn does not support loading a model in another version than the one that saved it
- One image per model: each built from its own lock, scanned and released alone
- Until the libraries differ, one image is simpler

#### [day2#check-similar] How should the similar-claims model 1.1.0 be deployed?

*Checkpoint*

**Question:** The similar-claims model 1.1.0 uses a newer scikit-learn than the triage model 1.0.0. Searches peak in the afternoon; claims to triage arrive all day. The team wants one image and one pod for both. What do you advise?

- A. One pod with both models: fewer things to run
- B. One image with both scikit-learn versions installed
- C. Two images from two locks, and two deployments with their own limits and probes
- D. Load the triage model under the newer library as it is; keep one pod

#### [day2#lab-2-4] The similar-claims endpoint

Lab 2.4 · 25 min

Add the similar-claims endpoint and compare its memory use and start-up time with the classifier.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D2_4_similar_claims.html)

- [ ] Read the similar-claims model artefact and its index (4 min)
- [ ] Add /v1/similar with a contract and no personal fields (9 min)
- [ ] Measure memory and time to ready for both models (7 min)
- [ ] Check (5 min)
- [ ] ✱ Stretch: Halve the index with float16 vectors and measure what it saves and what it changes in the results

#### [day2#wrap-up] Three things to keep from today

*Day 2 · wrap-up*

- **Build once, ship the digest.** Lock first, code last, two stages, a non-root user; deploy the digest that passed evaluation.
- **Scan, fix, rescan, record.** Fix what is reachable and fixable; secrets come from the runtime; list how environments differ.
- **Manifests are the contract with the cluster.** Kept as code: probes, limits, restarts and rollout settings, one image per model when libraries conflict.

#### [day2#next] Day 3: observe and size

*Next*

- Measure the service: response times, logs with no personal data, one slow request followed through
- Push it at three request rates against the insurer's speed target
- Workers, replicas and the cost of 1,000 predictions

## Day 3: Observe and size

Metrics, an SLI and saturation, logs, capture and traces, then the load the service carries and its cost

#### [day3#title] Observe and size

*SDAIA Academy · Deploying AI Services: Containers, Serving and Monitoring*

Day 3: Metrics, an SLI and saturation, logs, capture and traces, then the load the service carries and its cost

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-205

#### [day3#agenda] Observe and size

*Today*

- **Session 1 · Metrics, SLIs and saturation**: Rate, errors and duration, histogram percentiles, the latency SLI and SLO, saturation, predictions and dashboards as code
- **Session 2 · Logs, capture and traces**: Structured logs with a request id, redaction at the edge, a sampled capture of inputs and predictions, and traces of a slow request
- **Session 3 · Load testing**: Open and closed load, warm-up, steady rates, percentiles under load and the knee where latency breaks the objective
- **Session 4 · Sizing and cost**: Workers and replicas, headroom and a spare, saturation or model, screening by the objective, and the cost of 1,000 predictions

### Session 1: Metrics, SLIs and saturation

#### [day3#s1] Metrics, SLIs and saturation

*Session 1*

- Instrument a service with request, error and latency metrics
- Compute the 50th, 95th and 99th percentiles from histogram buckets
- State the latency SLI and SLO, and read saturation from utilisation and queue depth
- Define a dashboard as code with latency, errors and predictions

Course map: Day 3 of 4, session 1 of 4

#### [day3#three-questions] What did every caller feel?

*What to measure*

- **Rate.** Requests a second, by route. The claims system's traffic, as the triage model saw it.
- **Errors.** The share of requests that failed, by status. A 5xx is the triage model's fault; a 4xx is the caller's.
- **Duration.** How long requests took, as a distribution, not an average: the 95th percentile (p95) is the time 95% of requests finish within.

> **A model adds a fourth.** What it predicted: the share of each label, by version.

#### [day3#metric-types] Counters only go up; a histogram counts observations into buckets

*Prometheus metric types*

| Type | What it holds | The triage model uses it for |
| --- | --- | --- |
| Counter | a total that only increases; `rate()` turns it into a speed | `claims_requests_total`, `claims_predictions_total` |
| Gauge | a value that goes up and down | `claims_model_ready` |
| Histogram | a count per bucket boundary, plus a sum and a count | `claims_request_duration_seconds` |
| Summary | percentiles computed in the process | nothing: they cannot be added across replicas |

#### [day3#labels-cardinality] Every distinct set of label values is a new time series

*Labels on a metric*

```python
# file: src/claims_service/metrics.py
self.predictions = Counter(
    "claims_predictions",
    "Predictions made, by model version and label",
    ["model", "version", "label"])
```

- Labels on a metric split its count: 2 versions × 3 triage labels: **6 series**
- Add `claim_id`: a series per claim, and the monitoring system stores every one
- A label value is also data that leaves the service: never a member field

#### [day3#histogram-quantile] histogram_quantile finds the bucket and draws a straight line inside it

*Percentiles from buckets*

```text
# file: PromQL
histogram_quantile(0.95,
  sum by (le) (rate(claims_request_duration_seconds_bucket{route="/v1/triage"}[1m])))
```

> **Sum, then estimate.** Bucket rates add up across replicas; the 95th percentile of the sum is the 95th percentile of the service.

> **Only as precise as the buckets.** The triage model's boundaries are 0.1, 0.15 and 0.2 around the objective; with only 0.1 and 0.5 the estimate could be anywhere in between.

#### [day3#sli-slo] An SLI counts the good requests; an SLO says what share must be good

*Indicator and objective*

- **SLI: service level indicator.** Good requests divided by valid requests. For the triage model: triage requests answered within 150 ms, divided by all triage requests.
- **SLO: service level objective.** The target for the SLI: at least 95% within 150 ms at the peak, as the caller measures it. It is the head of claims operations' objective, written as a ratio.

```text
# file: PromQL: the SLI over 5 minutes
sum(rate(claims_request_duration_seconds_bucket{route="/v1/triage",le="0.15"}[5m]))
  / sum(rate(claims_request_duration_seconds_count{route="/v1/triage"}[5m]))
```

> **The bucket at 0.15 s is the SLI.** That is why the triage model has a bucket boundary exactly at the objective.

#### [day3#prediction-panel] The share of each label is the first sign that something changed

*The model's own signal*

- **37%** fast track in the training claims
- **47%** standard
- **16%** investigate

The panel `sum by (version, label) (rate(claims_predictions_total[1m]))` shows these shares live, per version. On Day 4, a new version whose shares differ by more than 10 points breaks a rollback criterion.

#### [day3#saturation] Saturation says how full the service is: utilisation and the queue

*How full it is*

- **Utilisation.** The share of its processor or memory that a replica uses, against what it may use. Near 100%, each extra request waits for a turn.
- **Queue depth.** Requests accepted but not yet being worked on. When it keeps growing, requests arrive faster than the replicas can serve them.

> **Saturation warns first.** The queue grows before the 95th percentile breaks the objective, and it says the cause is capacity, not the model.

#### [day3#dashboard-as-code] The dashboard is a file in the repository, reviewed like code

*Dashboards as code*

- `monitoring/dashboard.json`: four panels, each a PromQL query
- Grafana loads it at start from `monitoring/grafana/` (provisioning)
- The lab's check reads the file: a test of the dashboard
- A change to a metric name breaks a test, not the on-call engineer's night

- **Four panels.** Requests a second by status; error ratio; p50, p95 and p99 of triage; predictions a second by version and label.

#### [day3#check-metrics] How do you get the service's 95th percentile?

*Checkpoint*

**Question:** The triage model runs four replicas. Each exposes its latency histogram. The dashboard must show the 95th percentile of all triage requests in the last minute. Which query is right?

- A. avg of histogram_quantile(0.95, …) computed for each replica
- B. max of histogram_quantile(0.95, …) over the replicas
- C. rate of the duration sum divided by the rate of the count
- D. histogram_quantile(0.95, sum by (le) (rate(…_bucket[1m])))

#### [day3#lab-3-1] Rate, errors and latency

Lab 3.1 · 25 min

Expose request rate, error rate and latency histograms and graph the 50th, 95th and 99th percentiles.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D3_1_metrics.html)

- [ ] Add the counters and the latency histogram (8 min)
- [ ] Add the prediction distribution (4 min)
- [ ] Drive traffic and compute the percentiles (7 min)
- [ ] Read the dashboard file; check (6 min)
- [ ] ✱ Stretch: Move the histogram buckets and see how far the estimated 95th percentile moves

### Session 2: Logs, capture and traces

#### [day3#s2] Logs, capture and traces

*Session 2*

- Write one structured log line per request with a request id
- Redact personal fields before they reach a log or a trace, and test it
- Specify what a capture log keeps, samples and leaves out
- Follow one slow request through its spans to the slow step

Course map: Day 3 of 4, session 2 of 4

#### [day3#structured-logs] One JSON line per event, with the fields you will search on

*Logs a query can read*

```json
// file: runs/service.log
{"claim_id": "CLM-050017", "line": "health", "label": "investigate", "version": "1.0.0",
 "event": "triage", "request_id": "bf97fe2e0dc94165", "level": "info", "timestamp": "2026-11-15T06:40:42Z"}
{"method": "POST", "route": "/v1/triage", "status": 200, "ms": 28.37,
 "event": "request", "request_id": "bf97fe2e0dc94165", "level": "info", "timestamp": "2026-11-15T06:40:42Z"}
```

- Fields, not sentences: a structured log lets a query find every investigate label of version 1.0.0
- The **request id** joins every line of one request, and the claims system's own log

#### [day3#what-leaked] The start state's log, after 200 claims

*What the logs held*

**200 / 401** log lines with personal numbers after 200 claims

```python
# file: src/claims_service/app.py · start state
logs.get().info("triage", claim=claim.model_dump(),
                label=out["label"], version=m.version)
```

> **What goes wrong.** Logging the whole object "for debugging" copies the member block into every log store, backup and search index.

#### [day3#redact-at-edge] Do not log it; then redact what slips through; then test both

*Redaction*

1. **1 · Do not log it** log claim id, line, label, version: never the body
2. **2 · Redact** a logger processor masks national ids, mobiles and member fields
3. **3 · Test** `tests/test_redaction.py` sends a claim and searches the log

> **The first line is the defence.** A pattern cannot know every way personal data is written; not logging the body can.

#### [day3#capture-log] A capture log keeps what the model saw and said, sampled and without personal data

*Keeping the inputs*

```json
// file: capture record (illustration)
{"request_id": "bf97fe2e0dc94165", "claim_id": "CLM-050017",
 "model": "triage", "version": "1.1.0", "image": "sha256:4c1d…",
 "features": {"line": "health", "amount_sar": 18400, "channel": "app", …},
 "label": "investigate", "p_investigate": 0.41}
```

- Written at the endpoint after validation: the inputs the model really received, never the member block or the description
- Sampled by a hash of the claim id, for example 1 claim in 10, and kept for a stated time
- The claim id joins a record to its label when the label arrives

#### [day3#capture-uses] Input checks, label joins and the next training set all start from the capture

*What the capture is for*

1. **Endpoint** one record per sampled claim
2. **Capture store** in the Kingdom, kept 90 days
3. **Input check** Day 4: inputs this week against training
4. **Labels joined** weeks later, by claim id

> **What goes wrong.** Without a capture, Day 4's input check runs on what someone believes the traffic was. A request log holds status and time, not features.

#### [day3#spans] A trace is one request; each span is one step inside it

*One request, step by step*

| Span | Parent |
| --- | --- |
| `POST /v1/triage` | none: the root |
| `fastapi.endpoint` | the root |
| `triage` | fastapi.endpoint |
| `policy_lookup` | triage |
| `predict` | triage |

- Every span has a trace id, its own id, its parent's id and a duration
- OpenTelemetry writes them; the lab saves them to a file instead of a collector
- The same code sends them over OTLP in production

#### [day3#slow-request] Inside the slowest request

*Where the time went*

- **predict.** About 2 ms. Making the model faster would change nothing the caller feels.
- **policy_lookup.** A 120 ms call to the policy system, made only for health claims outside the network: **7.0%** of 401 requests in the course's run.

> **7% is more than 5%.** When more than one request in twenty takes the slow path, the 95th percentile falls inside it.

#### [day3#check-logs] Where should the national id stop?

*Checkpoint*

**Question:** The fraud-review service logs each request body at debug level, and the log search tool hides the national id field in its display. A colleague says that is enough. What do you answer?

- A. It is enough while debug logging stays off in production
- B. It is enough, because nobody sees the field
- C. It is not: the id is already stored; stop logging the body and test that no id reaches a log
- D. Encrypt the log store and keep logging the body

#### [day3#lab-3-2] Logs, redaction and a trace

Lab 3.2 · 25 min

Add structured logs with a request id, redact personal fields and follow one slow request through a trace.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D3_2_logs_traces.html)

- [ ] Find the personal fields in the current logs (4 min)
- [ ] Log JSON with a request id; redact at the edge (9 min)
- [ ] Add spans; find the slowest request and its slow span (8 min)
- [ ] Check (4 min)
- [ ] ✱ Stretch: Pass the request id to the policy lookup as a header and see it in the lookup's own log

### Session 3: Load testing

#### [day3#s3] Load testing

*Session 3*

- Write a load test that sends realistic requests at a fixed rate
- Run it at three rates and read percentiles, errors and throughput
- Locate the rate at which the 95th percentile breaks the objective

Course map: Day 3 of 4, session 3 of 4

#### [day3#the-objective] The latency objective: 95% of claims answered within 150 ms at 200 a second

*The objective*

- **150 ms** 95th percentile, measured by the caller
- **200 / s** the peak after a sandstorm or a flood
- **1%** most errors allowed

Written in `../data/objective.json` by the owner of the service, before anyone measured anything. A load test checks it by sending that traffic on purpose.

#### [day3#open-closed] Do real callers wait for each other's answers?

*Two kinds of load*

- **Closed.** A closed load: N users, each sends the next request after the last answer. When the triage model slows, the test sends less, and the queue a real caller meets never forms.
- **Open.** An open load: requests leave on a schedule, 200 a second, whatever the answers do. A slowdown shows as a queue and a higher percentile.

> **What goes wrong.** A closed test reports good percentiles exactly when the service is overloaded.

#### [day3#realistic-requests] One claim a hundred times a second is not the triage model's traffic

*Realistic traffic*

|  | loadtest/one_claim.csv | ../data/replay/week1.csv |
| --- | --- | --- |
| Claims | one motor claim | 3,000 claims: motor, health, property |
| Calls the policy lookup | never | about 7% of claims |
| What its 95th percentile measures | the fast path only | the path a claims handler waits on |

#### [day3#warm-up-rates] Warm up, then hold each rate long enough to count its tail

*Running it*

```bash
# file: terminal
uv run python tools/loadtest.py --rates 80 150 220 --seconds 20 --warmup 3 \
  --file ../data/replay/week1.csv --label "1 worker" --out runs/load.json
```

- The warm-up is not counted: first connections and caches are not the steady state
- 20 s at 150 a second is 3,000 requests: 150 of them are in the slowest 5%
- Choose rates so that one holds the objective and one breaks it

#### [day3#the-knee] Latency stays flat, then rises sharply: that bend, the knee, is the capacity

*Reading the result*

1. **Below the knee** p95 set by the slow path, about 120 to 130 ms
2. **At the knee** requests start to queue; p95 climbs past 150 ms
3. **Above it** the achieved rate stops following the target

> **Read three columns.** The 95th percentile, the error ratio, and whether the achieved rate kept up with the target.

#### [day3#check-load] What did this load test miss?

*Checkpoint*

**Question:** A team load-tests the fraud-review service with 50 users, each sending the next request when the last answer arrives. The 95th percentile stays at 40 ms while the service's own histogram shows 400 ms in the same minute. What explains it?

- A. A closed load: users waited for slow answers, so fewer requests were sent and timed exactly when it slowed
- B. The network between the test and the service
- C. The test had no warm-up
- D. The histogram buckets are too wide

#### [day3#lab-3-3] Three rates against the objective

Lab 3.3 · 25 min

Run a load test at three request rates and find where latency breaks the objective.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D3_3_load_test.html)

- [ ] Read the objective and the locust file (4 min)
- [ ] Make the requests realistic (5 min)
- [ ] Run three rates with a warm-up (10 min)
- [ ] Report where the objective breaks; check (6 min)
- [ ] ✱ Stretch: Run the same rates with k6 and compare the two tools' numbers

### Session 4: Sizing and cost

#### [day3#s4] Sizing and cost

*Session 4*

- Measure the rate one worker carries within the objective
- Screen configurations by the objective, then choose workers and replicas with headroom and a spare
- Compute the cost per 1,000 predictions of a configuration

Course map: Day 3 of 4, session 4 of 4

#### [day3#workers-replicas] Workers share a container; replicas are containers of their own

*Two ways to add capacity*

- **Workers.** `uvicorn --workers 2`: two Python processes in one container, each taking requests. Each holds its own copy of the model; together they use more than one processor.
- **Replicas.** `replicas: 3`: three pods, which the cluster can place on different machines and replace one at a time.

> **One process per processor is the usual start.** Python runs one thread of Python code at a time per process, so a CPU-bound service scales with processes.

#### [day3#headroom] Run each replica below its measured capacity, and keep one spare

*From capacity to replicas*

```python
# file: tools/sizing.py
def replicas_needed(target_rps, capacity_rps, headroom, spare=1):
    return math.ceil(target_rps / (capacity_rps * (1 - headroom))) + spare
```

> **Headroom 30%.** The share of capacity left unused: a replica measured at 160 a second is planned at 112.

> **One spare.** A rolling update or a lost node takes one replica away without breaking the objective.

#### [day3#saturation-or-model] Slow and saturated is a capacity problem; fast and wrong is a model problem

*Reading a slow hour*

| Signal | Saturation | Model problem |
| --- | --- | --- |
| 95th percentile | rises with the rate | as usual |
| Processor use, queue depth | near 100%, growing | as usual |
| Errors | timeouts and 503 at the peak | as usual |
| Label shares | as usual | moved |
| First action | add replicas, then check the sizing | compare inputs and versions; hold or roll back |

> **What goes wrong.** Retraining does not empty a full queue, and more replicas do not fix a wrong decision rule.

#### [day3#cost-per-1000] Cost per 1,000 predictions makes two configurations comparable

*The price of a prediction*

| The insurer's price sheet | SAR an hour |
| --- | --- |
| 1 virtual processor (vCPU) | 0.19 |
| 1 GiB of memory | 0.025 |
| 1 graphics processor (GPU) | 7.40 |

Three replicas of one worker (1 vCPU, 0.25 GiB each): 3 × 0.19625 = **SAR 0.589 an hour**.

200 a second is 720,000 predictions an hour: **SAR 0.00082 per 1,000**.

#### [day3#screen-then-cost] First drop every configuration that misses the objective; then compare cost

*Choosing a configuration*

| At 200 a second | p95 | SAR an hour | SAR per 1,000 | Verdict |
| --- | --- | --- | --- | --- |
| A · 2 replicas, 1 worker | 410 ms | 0.393 | 0.00055 | misses: out |
| B · 3 replicas, 1 worker | 131 ms | 0.589 | 0.00082 | **chosen** |
| C · 2 replicas, 2 workers | 128 ms | 0.785 | 0.00109 | meets, costs more |
| D · 1 GPU replica | 125 ms | 7.40 | 0.0103 | meets, costs most |

> **The objective is a filter, not a weight.** A cheap configuration that misses it is not a saving; it is a broken promise.

#### [day3#cpu-or-gpu] Would a graphics processor help the triage model?

*Processor or graphics processor?*

**SAR 0.0103** per 1,000 predictions on one GPU replica alone, at 200 a second

- The model takes about a millisecond; the slow path is a 120 ms wait for another system
- A logistic regression on ten features has little to run in parallel
- Graphics processors pay off for large neural networks and batches

#### [day3#check-sizing] How many replicas?

*Checkpoint*

**Question:** One replica of the fraud-review service holds its objective up to 60 requests a second. The target is 150 a second. The team plans 20% headroom and one spare replica. How many replicas does it need?

- A. 4
- B. 5
- C. 6
- D. 3

#### [day3#lab-3-4] Workers, replicas and cost

Lab 3.4 · 25 min

Tune workers and replicas to meet the latency objective and compute cost per 1,000 predictions.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D3_4_sizing_cost.html)

- [ ] Measure one, two and four workers at the target rate (10 min)
- [ ] Choose workers and replicas with headroom (6 min)
- [ ] Compute cost per 1,000 predictions (5 min)
- [ ] Check (4 min)
- [ ] ✱ Stretch: Price the same load on the cheapest configuration that breaks the objective and say what the head of claims operations would lose

#### [day3#wrap-up] Three things to keep from today

*Day 3 · wrap-up*

- **Measure what callers feel.** Rate, errors, latency, saturation and label shares; the SLI is the share of good requests.
- **Never write what you must protect.** Log fields, not bodies; capture features, sampled and redacted; traces find the slow step.
- **Size from a realistic open load.** Find the knee, screen by the objective, then add headroom and a spare and compare cost.

#### [day3#next] Day 4: release and watch

*Next*

- The triage model 1.1.0 on 10% of live traffic, compared like with like
- A faulty 1.2.0, rolled back within five minutes on written criteria
- Four weeks of changing claims, two alert rules and the on-call notes

## Day 4: Release and watch

Release on evidence, roll back a bad version, tell data drift from concept drift, hand over to the on-call engineer

#### [day4#title] Release and watch

*SDAIA Academy · Deploying AI Services: Containers, Serving and Monitoring*

Day 4: Release on evidence, roll back a bad version, tell data drift from concept drift, hand over to the on-call engineer

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-205

#### [day4#agenda] Release and watch

*Today*

- **Session 1 · Rolling, canary and shadow releases**: Blue-green, rolling, canary and shadow releases, and comparing a canary with the current version on the same metrics
- **Session 2 · Rollback on evidence**: Rollback criteria written before the release, who decides, rolling back first, and the recorded digest a rollback brings back
- **Session 3 · Data drift and concept drift**: Data drift and concept drift, stability per feature and segment, significant against large, and the evidence each needs
- **Session 4 · Alerts and a runbook**: Alerts on symptoms the caller feels, durations that stop flapping, a runbook the on-call engineer can follow and the person who decides a rollback

### Session 1: Rolling, canary and shadow releases

#### [day4#s1] Rolling, canary and shadow releases

*Session 1*

- Choose a release strategy for a change and its risk
- Send a fixed share of traffic to a new version
- Compare two versions on errors, latency and predictions

Course map: Day 4 of 4, session 1 of 4

#### [day4#strategies] Four ways to put a new version in front of callers

*Release strategies*

| Strategy | What callers get | Answers the question |
| --- | --- | --- |
| Rolling | pods replaced one at a time; all traffic moves in minutes | does it start and stay ready? |
| Blue-green | a full second copy; one switch moves everything, one switch back | can we undo in seconds? |
| Canary | a small share, say 10%, then more if it holds | is it better, or at least no worse, on real traffic? |
| Shadow | none: a copy of each request goes to it and its answer is thrown away | how would it behave, with no caller at risk? |

#### [day4#choose-by-risk] Choose the strategy from what could go wrong, and for whom

*Choosing*

- **A fix to logging.** No change in predictions: a rolling update, watched by the probes.
- **Triage model 1.1.0, a new algorithm.** Predictions change a little: a 10% canary with written criteria.
- **A new decision rule.** Who gets investigated changes: shadow first, then a canary.
- **A new contract version.** Callers must change too: a new path, `/v2/`, beside the old one.

#### [day4#blue-green-switch] Blue-green keeps two full copies, and one label decides which serves

*Blue-green on a cluster*

```yaml
# file: a Service for blue-green (excerpt)
kind: Service
metadata:
  name: triage
spec:
  selector:
    app: triage
    slot: green    # was: blue
```

- Blue runs 1.1.0 and green runs 1.2.0: two Deployments, each at full size
- The switch is one change to the selector; the switch back undoes it
- The cost is twice the replicas while the release lasts
- Every caller moves at once: it proves a fast undo, not a better model

#### [day4#shadow-mirror] A shadow copy must change nothing: its answer is stored, never returned

*Shadow on a cluster*

1. **1 · Request** reaches the gateway
2. **2 · Current version** answers the caller
3. **3 · Mirror** a copy goes to the new version; the gateway drops its answer
4. **4 · Compare** each version's capture log, joined by request id

- The shadow writes nothing and sends nothing: no referral, no update to the claim
- Its calls to the policy system double that system's load: agree on it first, or stub them

#### [day4#canary-steps] A canary grows in steps, and each step waits for enough requests

*A canary in steps*

1. **10%** judge after 200 canary requests
2. **25%** the same written criteria again
3. **50%** the same written criteria again
4. **100%** the old version stays ready for a rollback

| Traffic | Canary at 10% | Time to 200 canary requests |
| --- | --- | --- |
| Peak, 200 claims a second | 20 a second | 10 s |
| Night, 2 claims a second | 0.2 a second | about 17 min |

#### [day4#router] A hash of the claim id decides which version answers

*Splitting the traffic*

```python
# file: tools/router.py
def to_canary(claim_id: str) -> bool:
    bucket = int(hashlib.sha256(claim_id.encode()).hexdigest()[:8], 16) % 10000
    return bucket < STATE["weight"] * 10000
```

- The same claim always reaches the same version: a retry never gets a second opinion
- `POST /admin/weight` changes the share at once and records when and why
- On a cluster: two Deployments behind one Service in the ratio you want, or a weighted route of a gateway

#### [day4#like-with-like] Compare the two versions on the same hour of the same traffic

*Comparing*

- **Errors**: the share of 5xx answers of each version
- **Latency**: the 95th percentile of each, measured by the caller
- **Label shares**: fast track, standard, investigate
- **Agreement** with the delayed labels that have arrived

> **What goes wrong.** Comparing the canary with last week's dashboard: the traffic of a Thursday after a storm is not the traffic of a quiet Sunday.

#### [day4#check-strategy] Which release strategy?

*Checkpoint*

**Question:** The fraud team has a new model that changes which claims are referred to investigators. The head of the team will not let any claim be referred by it until the team has seen a week of its decisions on real claims. What do you propose?

- A. A 10% canary for a week
- B. A rolling update with readiness probes
- C. A shadow release for a week: copy each request to it and keep only the current model's answer
- D. Blue-green with a switch back if anything looks wrong

#### [day4#lab-4-1] A 10% canary

Lab 4.1 · 25 min

Send 10% of traffic to a new version and compare its metrics with the current one.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D4_1_canary.html)

- [ ] Start both versions and the router (5 min)
- [ ] Replay claims with 10% to the canary (7 min)
- [ ] Compare errors, latency and predictions (8 min)
- [ ] Write the release log entry; check (5 min)
- [ ] ✱ Stretch: Run 1.1.0 in shadow instead: copy every request to it, return only 1.0.0's answer, and compare

### Session 2: Rollback on evidence

#### [day4#s2] Rollback on evidence

*Session 2*

- Apply written rollback criteria to a canary's metrics
- Roll back within a time limit and record the evidence
- Name the person accountable for the decision

Course map: Day 4 of 4, session 2 of 4

#### [day4#written-criteria] Write the criteria before the release, while nobody is attached to it

*Rollback criteria*

Judge only after **200** canary requests. Roll back when any one holds:

1. Errors (500 or 503) above **1%**
2. 95th percentile above **150 ms**
3. Any label share more than **10 points** from the current version's

- **Head of claims operations.** Wrote them, decides, and is accountable. The on-call engineer executes, and rolls back first when one fires.

#### [day4#who-decides] One named person decides; the criteria let anyone act at once

*Accountability*

1. **1 · A criterion fires** the watch prints which one
2. **2 · Roll back** the on-call engineer sets the share to 0, as the runbook, the written on-call steps, says
3. **3 · Tell** Head of claims operations, with the evidence files
4. **4 · Diagnose** after traffic is safe

> **Roll back first, diagnose second.** Every minute spent finding the cause is a minute of claims triaged by a faulty version.

#### [day4#faulty-release] The triage model 1.2.0 on a 10% canary

*A faulty release*

- **18%** investigate share of 1.1.0
- **38%** investigate share of the 1.2.0 canary
- **40 s** from the release to share 0

> **What goes wrong.** A dashboard of errors and latency stays green the whole time.

#### [day4#rollback-by-digest] A rollback brings back the recorded version; it never rebuilds it

*What a rollback deploys*

```text
# file: release log (excerpt)
release 14   triage 1.2.0   image sha256:9fe1…   canary 10%
rollback 14  canary share 0 after 40 s; triage 1.1.0 keeps serving, image sha256:4c1d…
```

- During a canary, the rollback is a weight: set the canary's share to 0, as in lab 4.2
- After a full rollout, it is the previous manifest from the repository: the old digest, applied again
- Rebuilding "the old version" from its tag gives a new image that nobody has evaluated

#### [day4#find-the-cause] What changed between 1.1.0 and 1.2.0?

*Diagnose second*

```json
// file: models/triage-1.1.0/metadata.json
"decision": {"investigate_threshold": 0.3}
```

```json
// file: models/triage-1.2.0/metadata.json
"decision": {"investigate_threshold": 0.05}
```

The model file is fine; the decision rule beside it is not. Day 1 put the rule into the artefact so that it travels with the model, so a release can change behaviour without changing the model file.

#### [day4#evidence] A release log entry is the evidence an auditor will ask for

*The record*

| Row | Comes from |
| --- | --- |
| Canary requests judged, error ratio, p95, label shares | `runs/compare.json` |
| Seconds from the release to share 0, and the reason | `runs/router_events.jsonl` |
| Every answer after the rollback came from 1.1.0 | `runs/after_rollback.jsonl` |
| Image digest of each version | the release log and the pods' status |
| Cause, decided by, accountable | the metadata diff, and the runbook |

#### [day4#check-rollback] What does the on-call engineer do now?

*Checkpoint*

**Question:** At night, a canary has served 350 requests. Errors and latency are normal; its investigate share is 14 points above the current version's. The written criteria say more than 10 points means roll back. The head of claims operations is asleep. What should the engineer do?

- A. Set the canary's share to 0 now, then tell the head of claims operations, with evidence
- B. Wait for the head of claims operations to decide in the morning
- C. Keep the canary: errors and latency are normal
- D. Find the cause first, then decide

#### [day4#lab-4-2] Roll back a faulty version

Lab 4.2 · 25 min

Trigger the rollback criteria with a seeded faulty version and roll back within five minutes.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D4_2_rollback.html)

- [ ] Read the criteria; start the canary of 1.2.0 (5 min)
- [ ] Watch until a criterion fires (6 min)
- [ ] Roll back and time it (5 min)
- [ ] Find the cause; write the release log (6 min)
- [ ] Check (3 min)
- [ ] ✱ Stretch: Do the same rollback on the cluster with kubectl rollout undo and compare the time

### Session 3: Data drift and concept drift

#### [day4#s3] Data drift and concept drift

*Session 3*

- Compute a drift statistic per feature against the training data
- Name the shifted features and rule out a noisy one
- Tell data drift from concept drift and say which evidence each one needs

Course map: Day 4 of 4, session 3 of 4

#### [day4#two-drifts] The inputs can change, or what they mean can change

*When the world changes*

- **Data drift.** The distribution of the inputs moves: more claims through the app, larger motor amounts. Visible the day it happens.
- **Concept drift.** The link between inputs and the right label moves: the same claim should now be triaged differently. Visible only when the labels arrive.

> **At the cooperative insurer (the case organisation), labels arrive about two weeks after a claim.** In week 4, weeks 1 and 2 are labelled; weeks 3 and 4 are not.

#### [day4#psi] The population stability index (PSI) adds up how much each bin's share moved

*Measuring a shift*

```python
# file: tools/drift.py
def psi_from_shares(expected, actual):
    e = np.clip(expected, EPS, None)
    a = np.clip(actual, EPS, None)
    return float(np.sum((a - e) * np.log(a / e)))
```

- **< 0.1** stable
- **0.1 – 0.25** watch
- **≥ 0.25** shifted

#### [day4#drift-reference] Compare each week with the data the model learned from, not with last week

*Against what?*

- **Against the training reference.** Bins fixed once from the training claims. A slow move adds up week after week until it crosses the threshold.
- **Against last week.** Each week looks like the one before. A small move every week never crosses any threshold.

> **The reference belongs to the model version.** A retrained model brings its own training data, so the report names the version whose reference it used.

#### [day4#ks-decoy] Does a significant move matter?

*Significant or large?*

> **Recap.** A Kolmogorov–Smirnov (KS) test's p-value is how likely a move at least this large would be by chance alone; a small one is called significant.

| Week 3 | KS p-value | PSI | Verdict |
| --- | --- | --- | --- |
| policy tenure | 0.041 | 0.013 | moved about a month: negligible |
| channel | (category) | 0.277 | shifted |
| amount, all lines | 9e-32 | 0.075 | stable when pooled |

With 3,000 claims a week, a tiny move can be significant; PSI says whether it matters. Report it, and say that it does not matter.

#### [day4#by-segment] The claim amount's PSI in week 4, pooled and by line

*By line of business*

- **0.064** amount PSI, all lines, week 4
- **0.290** motor claims only
- **0.010 · 0.035** health · property

> **Compute drift where the model behaves differently.** A shift in one segment disappears in the pooled number.

#### [day4#concept-drift-hidden] Concept drift can hide behind inputs that look stable

*Concept drift*

| Illustration | Largest PSI of any feature | Agreement with the labels |
| --- | --- | --- |
| Week 9 | 0.04 | 74% |
| Week 10 | 0.05 | 72% |
| Week 11 | 0.04 | 66% |
| Week 12 | 0.05 | 61% |

- Every input is stable, but the right answer changed: a new pattern of staged motor accidents looks like ordinary claims
- A drift check on inputs cannot see it. Only the agreement with labels, week by week, shows it

#### [day4#what-labels-say] What can the insurer say about weeks 3 and 4?

*Four weeks of evidence*

| Week | Investigate share of the triage model 1.0.0 | Agreement with delayed labels |
| --- | --- | --- |
| 1 | 20% | 73.0% |
| 2 | 19% | 74.6% |
| 3 | 26% | not yet known |
| 4 | 26% | not yet known |

> **Say what each kind of evidence shows.** Input drift is certain now; whether the triage model is wrong in weeks 3 and 4 is unknown until their labels arrive.

#### [day4#check-drift] What should the drift report say?

*Checkpoint*

**Question:** In week 3, the region mix has a PSI of 0.02. Customer age has a KS p-value of 0.001 and a PSI of 0.03. The channel has a PSI of 0.31. Labels for week 3 arrive in two weeks. Which summary is right?

- A. Age and channel shifted; the model is degrading
- B. Channel shifted, so accuracy has fallen and the model must be retrained now
- C. Nothing shifted: two of three features are stable
- D. Channel shifted; age moved slightly and does not matter; accuracy is unknown until the labels arrive

#### [day4#lab-4-3] Drift in four weeks

Lab 4.3 · 25 min

Replay four weeks of claims, compute a drift statistic per feature and name the shifted ones.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D4_3_drift.html)

- [ ] Replay the four weeks through the service (5 min)
- [ ] Compute population stability and a KS test per feature (9 min)
- [ ] Name the shifted features; check the labels you have (7 min)
- [ ] Write the drift report; check (4 min)
- [ ] ✱ Stretch: Recompute the statistics with Evidently and compare its verdicts with yours

### Session 4: Alerts and a runbook

#### [day4#s4] Alerts and a runbook

*Session 4*

- Write an alert rule on error ratio and one on latency
- Test both rules against a recorded error spike
- Write a one-page runbook with the accountable person

Course map: Day 4 of 4, session 4 of 4

#### [day4#symptom-alerts] Alert on what callers feel, not on everything that can be measured

*Alerts*

- **Page someone.**
  - errors above 1% for two minutes
  - 95th percentile above 150 ms for five minutes
- **Put on a dashboard.**
  - CPU of one pod
  - one slow request
  - a label share moving slowly: a weekly drift report

> **What goes wrong.** An alert that fires and resolves by itself every few hours trains the on-call engineer to ignore it.

#### [day4#alert-rule] An expression, a duration, a severity and a runbook link

*A rule*

```yaml
# file: monitoring/alerts.yml
- alert: TriageLatencyP95High
  expr: histogram_quantile(0.95, sum by (le) (rate(claims_request_duration_seconds_bucket{route="/v1/triage"}[5m]))) > 0.15
  for: 5m
  labels: {severity: page}
  annotations:
    summary: The 95th-percentile triage latency is above the 150 ms objective
    runbook_url: RUNBOOK.md#latency
```

#### [day4#test-on-recording] Test alerts on a recording, before they wake anyone

*Testing the rules*

| Rules | Blip at minute 6 | Errors, minutes 12 to 18 | Latency from minute 22 |
| --- | --- | --- | --- |
| Reference: errors 1m, for 2m; latency 5m, for 5m | quiet | fires 14.0 to 18.8 | fires from 28.0 |
| Same, no `for:` | quiet | fires from 12.0 | fires from 23.0 |
| Latency over 1m, no `for:` | fires 6.0 to 7.8 | unchanged rule: 14.0 to 18.8 | fires from 22.0 |

#### [day4#runbook] One page the on-call engineer can follow in the middle of the night

*The runbook*

- **Accountable for a rollback decision:** the head of claims operations
- For each alert: what the caller sees, the first three checks
- When to roll back, and the exact command
- Who to tell: the head of claims operations, the platform channel, the data protection officer if personal data may have leaked

- **Linked from the alert.** `runbook_url: RUNBOOK.md#errors`: the page opens from the notification.

#### [day4#first-checks] Every alert starts with the same three questions, in the same order

*The first three checks*

- **1 · Is it full?** Ready replicas, processor and memory against their limits, requests in flight. If full: add replicas, then check the sizing.
- **2 · What changed?** The release log, the last apply, the label shares by version. If a release lines up with the alert: roll it back first.
- **3 · Is a dependency at fault?** The policy lookup span and the rate of `dependency-failed`. If so: tell its owner and keep answering with the typed error.

> **Write the commands down.** Each check is one dashboard panel or one command in the runbook, never typed from memory.

#### [day4#choose-capstone] Choose the model you will take to a monitored service

*Tomorrow*

- **The triage model.** The course's model, with every artefact you built this week.
- **The similar-claims model.** The second model, with its own memory, start-up and release questions.
- **Your own.** A model from your work, with synthetic or public data only.

Write the choice, the reason and the objective you will defend in `CAPSTONE.md`.

#### [day4#check-alerts] Why does this alert flap?

*Checkpoint*

**Question:** An alert on the 95th-percentile latency uses a 30-second rate window and no for: duration. It fires for a minute about twice a day and resolves by itself. Callers never complain. What is the best first change?

- A. Raise the threshold to 300 ms
- B. Lengthen the window and add a for: duration, then test on a recording
- C. Send it to a wider group
- D. Delete the alert

#### [day4#lab-4-4] Two alerts and a runbook

Lab 4.4 · 25 min

Write two alert rules and a one-page runbook for the on-call engineer, then choose the capstone model.

[Open the lab](https://sdaiaacademy.github.io/ae-205/labs/D4_4_alerts_runbook.html)

- [ ] Write the two rules without AI help (8 min)
- [ ] Test them on the recorded spike (6 min)
- [ ] Write the one-page runbook (8 min)
- [ ] Choose the capstone model; check (3 min)
- [ ] ✱ Stretch: Add a burn-rate alert on the error objective over two windows and test it on the same recording

#### [day4#wrap-up] Three things to keep from the course

*Day 4 · wrap-up*

- **Release on evidence.** A canary against written criteria, compared like with like, and a log entry with its files.
- **Roll back first.** A named person is accountable; the criteria let the person on call act at once.
- **Two drifts, two kinds of evidence.** Inputs show data drift now; labels show concept drift later; alerts are tested before they page.

#### [day4#next] Day 5: the capstone

*Next*

- Bring your `CAPSTONE.md` and a public GitHub repository with the service, its container file and manifests
- Dashboard and alerts as code, a load test against your objective, a recorded canary and rollback, a drift check
- Eight minutes to defend, four minutes of questions, one injected fault

## Capstone: Capstone: a monitored service and its defence

Eight minutes to show the service, four minutes of questions, and one fault injected by the assessor

#### [capstone#title] Capstone: a monitored service and its defence

*SDAIA Academy · Deploying AI Services: Containers, Serving and Monitoring*

Capstone: Eight minutes to show the service, four minutes of questions, and one fault injected by the assessor

AI Engineering Track · 4 teaching days + capstone day · 8 min talk and demo · 4 min Q&A · AE-205

#### [capstone#agenda] How the presentations run

*Capstone*

- **Expectations and final prep**: the rubric, a last rehearsal, then the first presentations
- **Presentations**: each one timed, with questions after it
- **Review and closing**: peer feedback, the trainer's review, what next

#### [capstone#rubric] The rubric

*How presentations are scored*

| Item | Value |
| --- | --- |
| Packaging and API | 20% |
| Container and deployment | 20% |
| Observability | 20% |
| Sizing against the objective | 15% |
| Release, rollback and drift | 25% |

> **Show results from at least two measured runs.** A claim without a number is a plan, not a result.

#### [capstone#format] 8 minutes to present, 4 to answer

*Format*

- **1 · The problem.** Who, what, why now. One slide.
- **2 · What you built.** Design, decisions, trade-offs. Then the live demo.
- **3 · What you measured.** Baseline, improvement, failures found, what comes next.

> **Peer feedback.** After each talk, everyone writes one strength, one question and one suggestion.

#### [capstone#what-to-submit] One public repository, and the command behind every number

*The submission*

- The service, its artefact and its contract tests
- A container file and the deployment manifests
- The dashboard and two alert rules, as files
- A README: load test against your objective, canary and rollback, drift check

> **No real personal data.** A public repository holds synthetic or public data only, and no key of any kind.

#### [capstone#injected-fault] The assessor breaks one thing; you show how you would know and what you do

*During the defence*

- **For example.** A model folder removed, a decision threshold changed, a slow dependency, a wrong image tag.
- **You show.** Which check, metric, alert or trace tells you, in your own running service.
- **You act.** Roll back, fix or explain, and say who you would tell.

#### [capstone#running-order] Who presents when

*Running order*

| # | Presenter | Project |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first presentation*

Rehearse once, record a backup, try the demo on this screen.

#### [capstone#now-presenting] Talk and demo

*Now presenting*

##### Questions

#### [capstone#review] What the presentations showed

*Trainer review*

- **Strongest patterns.** What several projects got right.
- **Common gaps.** What most projects would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **Your project stays yours:** keep it reproducible and add the next improvement you named today
- **Follow-up task:** run your capstone service on one week of replayed traffic and write a short incident note on what you saw
- **Next Academy courses:** AE-305, for retraining pipelines and online evaluation, and AE-307, for autoscaling and accelerators

#### [capstone#thanks] Thank you

*SDAIA Academy*

Deploying AI Services: Containers, Serving and Monitoring
