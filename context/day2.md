---
course: "Deploying AI Services: Containers, Serving and Monitoring"
code: "AE-205"
version: "2027.5.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-205/slides/day2.html"
---

# Deploying AI Services: Containers, Serving and Monitoring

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
