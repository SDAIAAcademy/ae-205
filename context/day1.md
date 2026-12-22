---
course: "Deploying AI Services: Containers, Serving and Monitoring"
code: "AE-205"
version: "2027.6.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-205/slides/day1.html"
---

# Deploying AI Services: Containers, Serving and Monitoring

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
