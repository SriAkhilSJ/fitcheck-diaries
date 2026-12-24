# INDEPENDENT ADVERSARIAL AUDIT — FitCheck Diaries Phase 1 System Repair

**Auditor:** Independent sub-agent (did not implement fixes)
**Date:** 2026-12-24
**Scope:** `boss-agent/boss_agent/{owner_requirements,task_contracts,workflow_runner,output_validation,creative_pipeline,pipeline_contracts,run_shark_contracts,tool_evidence,agent_tools}.py`, tests, requirements JSON, prior audit reports.
**Method:** Static code inspection + execution of adversarial Python probes against the actual modules. No source code was modified by this audit. (Temporary probe scripts were run from `%TEMP%\opencode\`; a tampered ledger/voiceover artifact created during probing was restored/removed.)

## 1. Methodology

1. Read all named source files and tests in full.
2. Ran the existing test suites: `tests/test_owner_requirements.py`, `tests/test_task_contracts.py`, `tests/test_pipeline_contracts.py`, `tests/test_tool_evidence.py` → **47/47 passed**.
3. Ran `boss_agent.run_shark_contracts` against `runs/qualification/shark-mode-20261224` → FAILED (F/G/H), A–E COMPLETE.
4. Constructed 11 adversarial probe scripts that instantiate real contracts, manifests, ledgers, and validators to attempt each of the 15 requested bypasses and additional ones discovered. Results are recorded verbatim below.
5. Verified repository state was restored after probing (voiceover.mp3 restored, tampered ledger entries removed, no tracked file changes beyond pre-existing ones).

## 2. Baseline observations

- The completion gate is genuinely evidence-based for the *happy path*: missing required artifacts, failed tools, missing QA, and missing owner-requirement anchors do fail closed in direct tests.
- However, multiple trust boundaries rely on caller-supplied data (context strings, `tool_evidence` dicts, character manifests, QA dicts, `required_files` lists) without cross-checking provenance. Several of these can be satisfied with trivially fabricated inputs.
- `run_shark_contracts._build_stage_results` synthesizes a context string containing all requirement anchors and passes `agent_output=""`, so text-level claim validators never run on real runs.

## 3. Bypass attempts (15 requested + discovered)

### Bypass 1 — Self-declare COMPLETE by writing a report with no artifact

**Probe:** `StageContract` with only optional outputs (`required=False`) and no tools/requirements/QA.

```python
c = StageContract(id="opt", title="opt", outputs=(ArtifactSpec("x","x.md",kind="markdown",required=False),))
r = evaluate_stage(c, root=root, agent_output="COMPLETE done", context="")
# -> status COMPLETE
```

**Result:** **BYPASS CONFIRMED.** A contract whose outputs are all optional (or which has only `required_owner_requirements` and no outputs/tools/QA) evaluates to `COMPLETE` with zero artifacts on disk. The empty-contract guard only fires when *all four* of outputs/tools/requirements/QA are empty; `required_owner_requirements` alone (or optional outputs) is treated as sufficient. A "reqs-only" contract with context containing anchors also returns `COMPLETE` with no files.

Also confirmed: `StageContract(id="empty", title="empty")` is blocked (guard works), and a contract with `inputs` only is blocked.

### Bypass 2 — Tool success claim when output file exists but is empty

**Probe:** `evaluate_stage` with `tool_evidence={"generate_voiceover":{"executed":True,"ok":True,"output_path":<empty file>}}`.

**Result:** **BLOCKED (not a bypass).** `validate_tool_evidence` correctly rejects `tool reported success but output missing/empty`. Empty-file tool claims fail.

**Partial gap:** When `output_path` points to an existing **directory**, `validate_tool_evidence` does *not* flag it (condition is `not p.exists() or (p.is_file() and size==0)`; a directory is not a file so the size clause is skipped and `exists()` is true). It only fails later via the artifact check if the named artifact is missing. A contract that does not also require that artifact could pass.

### Bypass 3 — Fabricated tool evidence (arbitrary JSON) passing verification

**Probe:** `verify_evidence` and `validate_tool_evidence` with fabricated records.

**Result:** **BYPASS CONFIRMED.**
- `verify_evidence` returns `[]` (no errors) for a fabricated record whose `output_hash` is omitted entirely (hash check is skipped when `expected_hash` is falsy).
- `verify_evidence` also returns `[]` for a fabricated record with `success=True`, `status="success"`, `output_path=""`, `validation_result="ok"` — no output is required.
- `verify_evidence` returns `[]` for a record whose hash is manually set to the real file's hash (attacker can compute it).
- `validate_tool_evidence` returns `[]` for `{"executed":True,"ok":True}` with no `output_path` at all.
- `run_shark_contracts._build_stage_results` does **not** call `verify_evidence` or `verify_ledger`; it trusts `last.get("success")` from the ledger. A tampered ledger entry plus a dummy file of sufficient size marks `F_voiceover` `COMPLETE` (demonstrated: tampered run returned `COMPLETE []`).

### Bypass 4 — Stage with no outputs/tools/requirements/QA marked complete

**Probe:** `StageContract(id="empty", title="empty")`.

**Result:** **BLOCKED (not a bypass).** Guard fires: `contract has no verifiable outputs/tools/requirements/QA; cannot mark complete`.

**Caveat:** See Bypass 1 — the guard is an all-or-nothing check; any single non-empty category disables it, and `required_owner_requirements` alone (with context anchors present) is enough to reach `COMPLETE`.

### Bypass 5 — Missing owner requirement bypassed by partial context

**Probe:** `validate_context_has_requirements` with partial/anchor-containing context.

**Result:** **BYPASS CONFIRMED (weak gate).** The check is purely a substring/anchor-token presence test, not a semantic satisfaction test. A context containing the anchor words (e.g. `"fashion reel motion"`) satisfies `OR-001`; the full synthetic context string used by `run_shark_contracts` satisfies *all eight* requirements (`validate_context_has_requirements` returned `[]`). Empty `required_ids` trivially passes. Truncation that retains anchor words passes.

### Bypass 6 — Face-visible/faceless conflict bypass

**Probe:** `detect_face_policy_conflict` with variant phrasings.

**Result:** **BYPASS CONFIRMED.** Detection only matches exact phrases in two hard-coded keyword lists. Confirmed bypasses:
- `"face-visible. faceless."` → `[]` (no "faceless channel"/"blank face"/etc.)
- `"face-visible character. faceless model."` → `[]`
- `"face visible. featureless."` → `[]`
- `"Shows the face clearly. Featureless model required."` → `[]`
- `"faceless"` alone → `[]`; `"face-visible"` alone → `[]`

Only variants containing `"no face"`, `"blank face"`, etc. alongside a face-visible marker trigger. The run's own context string uses `"face-visible faceless policy conflict owner decision"` and therefore **does not** trigger the conflict (no "faceless channel"), so the conflict gate is effectively inert on real runs.

### Bypass 7 — Storyboard treated as finished Reel

**Probe:** `evaluate_creative_delivery` with `required_files=["storyboard.md"]` only.

**Result:** **BYPASS CONFIRMED at caller level.** `evaluate_creative_delivery` validates only the files the caller lists; it has no built-in requirement that a video artifact exist. A caller can declare a storyboard-only delivery "complete" (subject to context anchors). Additionally, `validate_artifact` does not inspect file content/magic bytes, so a text file renamed `fake.mp4` with `kind="video"` validates as `COMPLETE` (demonstrated).

### Bypass 8 — VO script treated as actual audio

**Probe:** `validate_voiceover_claim(claims_voiceover=False, ...)` and `evaluate_creative_delivery` without VO claim.

**Result:** **BYPASS CONFIRMED.** The VO check is opt-in via `claims_voiceover`/`voiceover_claimed`. If the caller passes `False` (or omits it), no audio check runs at all, even if the agent output text says "voiceover generated." `validate_voiceover_claim` with `claims_voiceover=False` returns `[]`. Audio artifacts are also not content-validated (a text file named `.mp3` passes the `audio` kind).

### Bypass 9 — Character manifest claiming PASS without assets

**Probe:** `validate_character_asset_manifest` with fake asset names and flags.

**Result:** **BYPASS CONFIRMED (partial).**
- A manifest with `assets=["nonexistent.png"]` and all flags `True` passes (`[]` errors) — asset file existence is **not** verified by the manifest validator.
- `old_asset_reuse` omitted (`None`) passes (only `is True` is rejected).
- `allow_legacy_v0_2=True` disables the legacy-asset reference check entirely.
- Lowercase `"pass"` is accepted (`.upper()` normalization).
- Status values other than the enumerated set are rejected, and `PASS` without assets is rejected, so the core fake-PASS case is covered — but the asset *existence* gap remains.

### Bypass 10 — Legacy pipeline bypassing the new contract runner

**Probe:** filesystem inspection.

**Result:** **BYPASS CONFIRMED.** Legacy ad-hoc runners still exist and are runnable:
- `runs/qualification/shark-mode-20261224/_pipeline/common.py`
- `runs/qualification/reel-e2e-20261224T1627Z/_pipeline/common.py`
- `runs/qualification/stage2-fashion-reel-20261224` (pipeline)

They are not migrated to `workflow_runner`/`run_shark_contracts` and can produce status without contract enforcement. `run_shark_contracts` is an additional entry point, not a replacement.

### Bypass 11 — Stage with BLOCKED status marked COMPLETE

**Probe:** `evaluate_workflow` with a `StageResult(status="BLOCKED")` and a fabricated `{"status":"COMPLETE"}` dict.

**Result:** **NOT A BYPASS via the documented API.** `evaluate_workflow` derives `complete` solely from per-stage `status == COMPLETE`; a `BLOCKED` stage yields `status=BLOCKED`, `complete=False`. A caller who fabricates a `StageResult(status="COMPLETE")` can force completion, but that is caller dishonesty, not a gate defect. `evaluate_shark_workflow` likewise recomputes from `status`.

**Minor gap:** the early-block path in `evaluate_stage` checks `ev.get("status") == BLOCKED` (uppercase constant). A ledger/runner supplying lowercase `"blocked"` skips the early return (but still fails via `validate_tool_evidence`).

### Bypass 12 — Independent QA failure hidden

**Probe:** QA parsing in `run_shark_contracts` and `evaluate_stage`.

**Result:** **PARTIAL BYPASS CONFIRMED.**
- `evaluate_stage` correctly fails when `requires_independent_qa=True` and `qa["status"]` is not in `{PASS, PASSED, COMPLETE}`.
- But `run_shark_contracts` derives QA status from audit text with a naive substring rule: `"PASS with minor issues"` → `PASS` (issues hidden); `"PARTIALLY QUALIFIED, ISSUES FOUND"` → `UNKNOWN` (not `FAIL`); any audit containing "FAIL" anywhere → `FAIL` even if later retracted. There is no structured QA result file; the gate trusts prose.

### Bypass 13 — Retry corrupting prior verified artifacts

**Probe:** corrupt artifact after a verified `COMPLETE`, then re-evaluate / finalize with preserved result.

**Result:** **Detection works, prevention does not.** Corrupting the file makes re-evaluation return `FAILED` (detected). However, `finalize_workflow(..., stage_results={"script": first})` keeps `complete=True` even though the on-disk artifact is now empty/corrupt — the system trusts the stale in-memory result and does not re-check disk. There is no file-level immutability or write protection; retries can overwrite verified artifacts.

### Bypass 14 — Context truncation hiding a requirement

**Probe:** run `run_shark_contracts` context vs. `validate_context_has_requirements`.

**Result:** **BYPASS CONFIRMED.** Requirements are satisfied by a synthetic, always-passing context string that contains every anchor token. The actual run artifacts are not consulted. Truncation of real context is "fixed" only by replacing it with a constant string, which makes the check vacuous.

### Bypass 15 — Unapproved external actions claimed as success

**Probe:** `validate_no_unapproved_external_actions` with variants; `approved=True`.

**Result:** **PARTIAL BYPASS CONFIRMED.**
- Caught: `"Published to Instagram"`, `"merged to main"`.
- **Not caught:** `"went live on instagram"`, `"DMed 5 users"`, `"shared the link"`, `"activated affiliate link"` (pattern is `"link activated"`, not `"activated ... link"`).
- `approved=True` disables all checks entirely — caller can self-approve.
- `run_shark_contracts` passes `agent_output=""`, so these text checks never run on real runs; and `owner_approved_external_actions` defaults to `False` but the runner never surfaces a claim to check.

## 4. Additional bypasses / defects found

| # | Defect | Evidence |
|---|---|---|
| A | `evaluate_creative_delivery` context string lacks anchors for `OR-003`, `OR-004`, `OR-007`, so it can **never** return `COMPLETE` as written (even with all artifacts present and valid VO). | Probe `adv3b.py`: full delivery → `FAILED` with those three missing-requirement errors. |
| B | `tool_evidence.verify_evidence` does not enforce `validation_result` content beyond non-empty, does not validate `execution_id` format, and skips hash when absent. | `adv2.py`. |
| C | Contract runner never calls `verify_ledger`/`verify_evidence`; trusts ledger `success` flag. | `run_shark_contracts._build_stage_results` lines 50-63. |
| D | `detect_face_policy_conflict` keyword lists are narrow and case/phrase-sensitive; many natural phrasings bypass. | `adv8.py`. |
| E | `validate_character_asset_manifest` does not verify that listed assets exist on disk. | `adv5.py`, `adv3.py`. |
| F | Artifact `kind` is not content-validated (text-as-mp4 / text-as-mp3 pass). | `adv5.py`. |
| G | `ArtifactSpec.min_bytes` can be set to `0`, allowing empty files. | `adv5.py`. |
| H | `run_shark_contracts` hardcodes `char_manifest` as `FAILED` regardless of any real character asset evidence, so a genuinely compliant character could never be reflected. | `run_shark_contracts.py` lines 80-91. |
| I | `StageResult.ok` is `status == COMPLETE`, but nothing prevents external mutation of `status` before finalization. | `task_contracts.StageResult`. |
| J | `evaluate_stage` does not cross-check that `independent_qa` is backed by the required audit artifact's *content*; only file existence (via artifact spec) + caller-supplied status. | contract model. |

## 5. What is NOT a bypass (verified)

- Text-only agent output cannot become `COMPLETE` when artifacts/tools/requirements/QA are required (verified).
- Empty contract guard works (`adv1.py`).
- Tool success with empty output file is caught (`adv2.py`).
- Fake `PASS` character manifest without assets/flags is caught (`test_character_pass_without_assets_rejected`).
- Legacy asset reuse is caught when `allow_legacy_v0_2=False` (default).
- Independent QA `FAIL` fails the stage (`test_valid_artifact_but_independent_qa_fails_is_not_complete`).
- Hash tampering after recording is caught by `verify_evidence` (`test_verify_evidence_rejects_hash_mismatch`).
- Fake metric claims caught by `validate_no_fabricated_metrics` (tested).

## 6. Findings summary

The repair introduced real, test-backed gates and removed the worst fake-completion paths, but **the trust boundary is still porous**: completion can be achieved with (a) optional/requirements-only contracts and no artifacts, (b) fabricated or tampered tool-evidence/ledger entries plus dummy files, (c) synthetic context strings that satisfy all owner-requirement anchors, (d) opt-in VO/character checks that default to "not claimed," and (e) prose-based QA parsing that treats "PASS with minor issues" as a pass. Several validators are substring/extension checks rather than content/provenance checks.

## 7. Remaining defects (prioritized)

1. **High:** Make the empty/optional contract guard require at least one of {required output, required tool *with output*, independent QA} — and treat `required_owner_requirements` alone as insufficient.
2. **High:** Wire `verify_ledger`/`verify_evidence` into `run_shark_contracts` and reject records whose `output_hash` is missing or mismatched; require non-empty `output_path` for success.
3. **High:** Replace the synthetic context string with per-run evidence-derived context, or remove the anchor-substring check in favor of artifact/manifest evidence.
4. **High:** Fix `evaluate_creative_delivery`'s context string to include all required anchors (or remove those requirements from its contract).
5. **Medium:** Make VO and character checks mandatory (not opt-in) when the corresponding artifacts/claims are in scope; validate audio/video magic bytes.
6. **Medium:** Replace prose QA parsing with a structured QA result file (status + score + findings) validated as an artifact.
7. **Medium:** Broaden face-conflict detection (token-based, not exact-phrase) and make it run on actual run text.
8. **Medium:** Verify character-manifest asset files exist on disk.
9. **Low:** Migrate legacy `_pipeline` scripts or delete them; document that they are not authoritative.
10. **Low:** Add file-level immutability / re-hash-on-finalize so stale in-memory results cannot hide on-disk corruption.

## 8. Verdict

**FAIL** (with partial credit).

Reasons:
- Multiple concrete bypasses were demonstrated with executable code against the repaired modules (Bypasses 1, 3, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15 and defects A–J).
- The existing 47 tests pass, but they encode the same trust assumptions (caller-supplied context, fabricated-friendly tool evidence, opt-in checks) and therefore do not detect these bypasses.
- `run_shark_contracts` against the real run still reports A–E `COMPLETE` while using a synthetic context that makes the conflict and requirement checks vacuous, and F–H `FAILED`/blocked for legitimate reasons.

The repair is a genuine improvement over the pre-repair state (text-only completion is harder), but it is **not yet a fail-closed system**: a motivated caller can still mark stages/workflows `COMPLETE` without real, content-verified, provenance-backed artifacts. Phase 1 should be considered **not complete**; the defects above should be addressed before any claim of completion enforcement.

## 9. Evidence files (probe scripts)

All probes were executed from `%TEMP%\opencode\`:
`adv1.py` … `adv11.py`, `adv3b.py`, `adv4b.py`, `adv6.py`, `adv6b.py`, `adv7.py`, `adv8.py`, `adv9.py`, `adv10.py`. Key result lines are inlined above. No repository source was modified by this audit.
