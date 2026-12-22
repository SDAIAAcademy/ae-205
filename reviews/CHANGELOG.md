# Changes

## 2027.6.0 (2026-12-22)

Outcome 1 names work that the labs ask for, and two solution scripts no longer stop when Docker hangs. No slide, data, lab step, lab result or answer key changed.

- Outcome 1 said "given a deployment diagram with the components unlabelled", and no task hands out that diagram. It now says "given the claims service they build and run in Labs 1.1 to 3.1". Its evidence stays.
- Solutions of Labs 2.1 and 2.3: when `docker info` or `kubectl cluster-info` gives no answer within 30 seconds, the script goes on without a container runtime or cluster, as the lab's own check already does. Before, it stopped with an error.

## 2027.5.0 (2026-12-20)

The course promises only what it holds. No lab code, data, solution, checkpoint key or practice-question key changed.

- Assessment: the supervised entry quiz and exit check are no longer promised, because the course holds no paper for them. Their 20% is shared among the other parts: the capstone repository is now 75% of the grade (it was 60%) and the live defence 25% (it was 20%). Passing is 70% overall, with at least 60% on the capstone rubric.
- Pre-work: the course never held a pre-work file. The README now gives a short list to revise before Day 1, the setup of the labs and the practice questions as a self-check; the format line says so.
- Outcome 1: its evidence is now the labs on the six components (1.1, 1.2, 1.3, 2.1, 2.3 and 3.1) and the practice questions on their order and roles, in place of a labelled diagram that no task asked for.
- Day 1 notes (`title`, `path-to-prediction`) no longer refer to the pre-work, the entry quiz or the exit check.

## 2027.4.2 (2026-12-20)

Corrections after a fact audit. Lab code, data, solutions, the capstone brief, and the keys of the checkpoints and the practice bank are unchanged.

- Day 1: triage 1.1.0 is about 50 times larger on disk than 1.0.0 (2.5 MB against 50 KB), not 38 times (1.9 MB); the model was trained on the first 40,000 rows of `claims.csv`, which holds 50,000; the notes say that the sha256 changes at every export.
- A pod whose model did not load: the course's manifest also asks `/readyz` in its startup probe, so the pod shows "Startup probe failed" and is restarted after about a minute. The Day 1 and Day 2 notes, the pod-events table and the capstone notes now say so, and the Day 2 checkpoint names a pod without a startup probe.
- Day 2, build cache: a change to `uv.lock` rebuilds everything from the first line shown, not the second. Lab 2.1: the check reports five findings on the naive file, not four.
- `CLAIMS_LOOKUP_MS` is the simulated length of the policy lookup, not a timeout (lab 2.2, Day 4 first checks).
- Day 3: the rates on the warm-up slide are those of the lab page; the solution uses 40, 100 and 220. Lab 3.1's metrics answer four questions, not three.
- Day 4 and lab 4.3: in week 4 channel shifted in motor and property, with health at "watch"; it shifted in every line only in week 3. Motor is about half of all claims, not a minority.
- Reworded so that only the key is right: option D of the Day 2 checkpoint on the similar-claims model, and the practice item on two scikit-learn versions. One reason in the practice item on liveness and `/readyz` no longer says that only liveness failures restart a pod.
- README: AE-204 added to the prerequisites, and the outcomes match `course.json`.

## 2027.4.1 (2026-12-20)

Trainer notes only: slides, labs, data, solutions, the capstone brief, checkpoint keys and the practice bank are unchanged.

- Nine slides asked the room for an answer it could already read in the session's outcomes, the heading or the slide before: the path to a prediction, the artifact store, the asynchronous endpoint and loading the model (Day 1), which finding first (Day 2), what to measure and what the capture is for (Day 3), the shadow copy and the faulty release (Day 4). Each now asks a question whose answer is not yet on the screen.
- Day 3, choosing a configuration: configuration A costs a third less than B (SAR 0.393 against 0.589 an hour), not half.

## 2027.4.0 (2026-12-16)

Pacing pass to the teaching standard of 15 Dec 2026. Slides only: labs, data, solutions, the capstone brief, checkpoint keys and the practice bank are unchanged.

- Day 1 opens with a course map and a four-line refresher (lock file, hash, contract and status codes, roll back); a slide that borrows an idea from another course now carries a one-line recap instead of a "Recall from" kicker, and points to the course with depth only in the notes.
- Each of the 55 terms of the new course.json "terms" list is introduced with `<dfn>` where the room first meets it, and nothing on a slide, its kicker or its heading uses it earlier. Words used before their day (canary, drift, runbook, startup probe, percentile, trace, load test) are reworded on the earlier slides.
- Progressive reveal on every content slide with three or more points, the closing slides included; each slide's notes say what each press shows and what to ask before it.
- Headings no longer give away measured results before the press (the pickle's 8 of 10, the leaked log lines, the slow request, the GPU cost, the faulty release, the pooled amount); lab-step kickers name the idea instead. Day 4's rollback-by-digest slide now follows the faulty release whose log it shows, and Day 2 no longer gives the policy lookup's wait before Day 3's trace finds it.
- Day 2's placement slide recaps the four classification levels itself, since FN-106 is not a prerequisite.

## 2027.3.1 (2026-12-15)

- Lab 2.2: the check tells an advisory service it could not reach from a finding. When pip-audit ends without "Found" or "No known vulnerabilities found" (a connection reset, "Could not connect"), the check says nothing was scanned, that this is not a finding, and to run it again or point pip-audit at OSV (`PIP_AUDIT_VULNERABILITY_SERVICE=osv`). The lab page, the answer key, the trainer notes and `S2_2.py` (which falls back to OSV) say the same.
- Lab kit: the service's own request ids reach the log unchanged. The redaction rewrote a random id that held ten digits in a row looking like a national id or a mobile number (about 1 id in 300), so the log no longer matched the `X-Request-ID` header; `logs.new_request_id()` now draws such an id again. A caller's own id still goes through the redaction. New test `test_a_new_request_id_reaches_the_log_unchanged`.

## 2027.3.0 (2026-12-14)

Aligned with the AI Engineering badge track: this course now owns the deployment and first-monitoring topics of the track, and recalls AE-204 for the software-engineering ones.

- Prerequisites: AE-204 Software Engineering and Integration for AI Services added.
- Added (day 1): `artifact-store` (session 2), on keeping model files in an artifact store with the hash in the registry record; `async-endpoint` (session 3), on a job id, a queue and a result to collect for long jobs. `serving-patterns` now has an asynchronous row.
- Added (day 2): `tag-or-digest` and `ship-what-passed` (session 1), on deploying the digest that passed evaluation; `env-differences` (session 2), on comparing staging and production configurations; `manifests-as-code`, `rollout-capacity` and `restart-policy` (session 3), on infrastructure as code, maxUnavailable and maxSurge, restart policies, back-off and a spare replica; `image-per-model` (session 4), on one image per model when libraries conflict. The checkpoint `check-similar` now asks about a library conflict.
- Removed (day 2): `setting-read-when` (its content is in the notes of `setting-not-applied`, now a recall of AE-204) and `replicas-autoscaling` (autoscaling belongs to AE-307).
- Added (day 3): `sli-slo` and `saturation` (session 1); `capture-log` and `capture-uses` (session 2); `saturation-or-model` and `screen-then-cost` (session 4).
- Added (day 4): `rollback-by-digest` (session 2) and a digest row in `evidence`; `concept-drift-hidden` (session 3). Session 3 is now "Data drift and concept drift"; `what-labels-say` points delayed labels and retraining to AE-305.
- Sessions: titles, summaries and outcomes of day 1 sessions 2 and 3, all day 2 sessions, day 3 sessions 1, 2 and 4, and day 4 sessions 2 and 3; outcomes LO3 to LO7 and the description follow the new content.
- Lab 2.4: a check-yourself question on a separate image for a model with a newer library. No kit change.
- Practice: 20 exam-style questions, one or more per session, from `q-rule-outside-file` to `q-page-on-symptoms`.
- Tightened: wording on days 1 and 2 to keep each day within the pace band.
- Sources: MLflow artifact stores, scikit-learn model persistence, Docker image pull by digest, Kubernetes Pod lifecycle, Kubernetes declarative management, OpenTofu, Google SRE book on service level objectives.
- Case: the invented organisation and model names are replaced by descriptions (a cooperative insurer, the case organisation; the triage model; the similar-claims model) and the regions by coded labels r1 to r6. The kit's package is now `claims_service`, the workspace `claims-labs`, the variables `CLAIMS_*`; the Kubernetes files are `triage.yaml` and `similar.yaml`. Models, metrics and lab checks are unchanged.
- Review (day 1): `typed-errors` is now the one recall of AE-204's status semantics, and a 502 `dependency-failed` tells the caller not to retry, as in AE-204 (the kit's `CONTRACT.md` says the same); `async-endpoint` recalls AE-204's job id and teaches the deployment: front end, queue, workers scaled on queue depth, result store; `versioned-path` notes build on AE-204's version ids; the FN-102 recall names the course only. Wording trimmed to keep day 1 within the pace band.
- Review (days 2 and 3, labs 2.2 and 4.1): the file list of `manifests-as-code` is aligned again; `rollout-capacity` says the first two rows leave less than the plan at the peak, not that the objective breaks; `prediction-panel` rounds the fast-track share to 37%; day 2 wording trimmed to the pace band; roles keep neutral wording (no gendered pronouns) in slides and lab 4.1; a grammar slip from the renaming fixed in lab 2.2's trainer notes.
- Review (day 4): added `blue-green-switch`, `shadow-mirror` and `canary-steps` (session 1), on switching a Service's selector, mirroring without side effects, and canary steps that wait for enough requests; `drift-reference` (session 3), on comparing each week with the training reference kept with the model version; `first-checks` (session 4), on the runbook's first three checks. Sources: Kubernetes Service, Kubernetes Gateway API request mirroring. The description says cooperative insurer, as the case does.
- Review (practice): the key was the strictly longest option in 38 of 56 single-answer questions; wrong options of 27 questions now carry plausible, still-wrong detail and some keys are shorter (now 12 of 56). `q-artefact-pins` replaces a wrong option that also worked with a lower bound on the library; `q-cost-per-1000` replaces a wrong value its stated mistake did not produce and orders the amounts; `q-liveness-on-readyz` gives the restart at about 25 seconds (probes at 5, 15 and 25 s); `q-edit-undone` uses no clock times. Ids, keys, levels and sessions are unchanged.
- Review (day 2): `placement` is now a recall of FN-106's classification levels and transfers, applied to each service; wording trimmed to stay within the pace band.
- Review (day 4): the checkpoint `check-rollback` says "at night" instead of a clock time, and stays within 120 words on screen.
- Review (lab 3.2 kit): `tests/test_redaction.py` searched the raw text of the log and span files, so a random trace, span or request id that held ten digits starting with 1 or 2 failed the test in about 7% of runs. It now searches every value of every JSON line except the random hex ids (`trace_id`, `span_id`, `parent_id`, `request_id`), so it never flakes and still finds a national id or a mobile number in any field that carries data.

## 2027.2.0 (2026-11-24)

- Added: `setting-read-when` and `setting-not-applied` (day 2, session 2), on settings bound at start-up against settings read at run time, and on diagnosing a change that did not take effect.
- Added: a check-yourself question in lab 2.2 with `tools/settings_binding.py` in the lab kit; the solution `S2_2.py` runs it.
- Added: the practice question `q-setting-read-once`.
- Notes: `rolling-update` (day 2) says that an edited ConfigMap starts no rollout and how to roll new pods.
- Tightened: `config-from-env` (day 2), one bullet moved into the notes.
- Sources: Kubernetes ConfigMaps, kubectl rollout restart, docker compose restart.
