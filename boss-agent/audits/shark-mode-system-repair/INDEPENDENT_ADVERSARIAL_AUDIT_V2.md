# INDEPENDENT ADVERSARIAL AUDIT V2 — FitCheck Diaries Phase 1 System Repair

**Auditor:** Independent sub-agent (did not implement fixes; verified by executing Python against the actual modules)
**Date:** 2026-12-24
**Scope:** `boss-agent/boss_agent/{task_contracts,owner_requirements,tool_evidence,creative_pipeline,pipeline_contracts,run_shark_contracts,agent_tools}.py`, tests, `runs/qualification/shark-mode-20261224`, prior audit `INDEPENDENT_ADVERSARIAL_AUDIT.md`.
**Method:** Static code inspection + execution of adversarial Python probes. No source code was modified by this audit. (Temporary probe scripts under `%TEMP%\opencode\`; a stray `PYEOF` artifact in `run_shark_contracts.py` was worked around by exec-trimming in probes, not edited.)

## 1. Summary

The repair commit (`14b7958`) closed most of the bypasses identified in V1. Executed verification confirms **9 of the 10 claimed fixes are implemented and working** on the real run path. One claimed fix (face-conflict broadening) is **not actually implemented** — `detect_face_policy_conflict` is byte-identical to the pre-repair version. Several primitive-level trust boundaries remain porous, and a stray `PYEOF` token breaks module import.

- Existing tests: **322/322 passed**.
- `run_shark_contracts` against `shark-mode-20261224`: **A–D COMPLETE, E–H FAILED** (stricter than V1's A–E COMPLETE; face conflict now fires on real run text).
- New re-bypasses demonstrated: **7** (listed in §4).

## 2. Verification of claimed fixes

| # | Claimed fix | Verified? | Evidence |
|---|---|---|---|
| 1 | Empty/optional contract guard requires ≥1 of {required output, required tool, independent QA}; `required_owner_requirements` alone insufficient | **YES** | `StageContract(required_owner_requirements=("OR-001",))` → `FAILED` with `"required owner requirements alone cannot mark complete"`. Optional-output-only and empty contracts also `FAILED`. |
| 2 | Magic byte validation for video/audio/image artifacts | **YES** | Text file renamed `.mp4` → `"not a valid video file (bad magic bytes)"`. Text-as-`.mp3` → caught. Real `ID3` header → passes. |
| 3 | `tool_evidence` ledger requires `output_path`, `output_hash`, valid `validation_result` for success | **YES** | `verify_evidence` rejects empty `output_path`, missing hash, and invalid `validation_result` (e.g. `"bogus"`). |
| 4 | `verify_evidence` checks output file magic bytes | **YES** | Text file with `artifact_type="audio"` → `"output is not a valid audio file"`. |
| 5 | `run_tool` records execution in ledger | **YES** | After `run_tool("orchestrator","skills_list", env=...)`, ledger contains 1 record with matching `tool_name`/`status`. |
| 6 | `run_shark_contracts` uses `verify_evidence`, derives context from canonical owner requirements + artifacts, uses structured QA (`qa_result.json`) | **YES** | `_build_stage_results` filters ledger records through `verify_evidence`; context built from `owner_requirements.json` + artifact text; `structured_qa` loaded from `evaluation/qa_result.json` when present; prose-only audit → `FAIL` with `"prose-only audit is not a structured QA result"`. |
| 7 | Face-conflict detection broadened (token-based) | **NO — NOT IMPLEMENTED** | `detect_face_policy_conflict` is unchanged from pre-repair: same two hard-coded keyword lists. `"face-visible character. faceless model required."` → `[]`; `"face visible. blank face."` → `[]`; `"shows face. blank face."` → `[]`. The commit modified `UNAPPROVED_ACTION_PATTERNS` and `validate_character_asset_manifest`, not this function. |
| 8 | Character manifest validator checks asset files exist on disk (when root provided) | **YES** | Manifest with `assets=["missing.png"]` + `root=` → `"character asset file missing on disk: missing.png"`. Without `root`, no check (unchanged). |
| 9 | Unapproved external action patterns broadened | **YES (partial)** | Now catches `"went live on instagram"`, `"DMed 5 users"`, `"shared the link"`, `"activated affiliate link"`, `"Published to Instagram"` (all previously missed variants). See §4 for remaining gaps. |
| 10 | `evaluate_creative_delivery` context string includes all required anchors | **YES** | With full delivery (artifacts + VO + char manifest) now returns `COMPLETE` (was `FAILED` for OR-003/OR-004/OR-007). `validate_context_has_requirements` returns `[]` for all required IDs. |

## 3. Real run result (`shark-mode-20261224`)

```
A_research                COMPLETE
B_creative_battle         COMPLETE
C_selection               COMPLETE
D_final_script            COMPLETE
E_compliance              FAILED   owner character direction conflicts with faceless-channel rule
F_voiceover               FAILED   required tool not executed: generate_voiceover
G_independent_audit       FAILED   face conflict + no structured qa_result.json
H_handoff                 FAILED   face conflict + no structured qa_result.json
Workflow: FAILED (not complete)
```

Stricter than V1 (E now fails because the face-conflict gate fires on real run text). F fails because no verified ledger entry exists for `generate_voiceover` (correct — VO artifact is not real audio). G/H fail because no `evaluation/qa_result.json` (prose audit rejected).

## 4. Re-bypass attempts and results

### Closed (no longer work)
- Optional/requirements-only contract → `COMPLETE` with zero artifacts (Fix 1).
- Text file renamed `.mp4`/`.mp3` as artifact (Fix 2 magic bytes).
- Fabricated ledger record with missing hash / empty `output_path` / bad `validation_result` (Fix 3).
- Text file with `artifact_type="audio"` passing `verify_evidence` magic check (Fix 4).
- Prose-only audit satisfying independent QA (Fix 6 structured QA).
- Character manifest `PASS` with non-existent assets when `root` provided (Fix 8).

### Still open

**RB-1 — Fabricated `tool_evidence` at the `evaluate_stage` primitive (HIGH).**
`evaluate_stage` accepts caller-supplied `tool_evidence` dict and never calls `verify_evidence`/`verify_ledger`. A caller can pass `{"generate_voiceover":{"executed":True,"ok":True,"output_path":<real file>}}` with no ledger entry and obtain `COMPLETE` (demonstrated). `run_shark_contracts._build_stage_results` mitigates this on the real run path by verifying ledger records, but `workflow_runner.run_stage` and direct callers do not. The trust boundary is enforced only at the runner layer, not the primitive.
- *Fix:* make `evaluate_stage` verify `tool_evidence` against the ledger when a ledger path is configured, or require a verified ledger record reference (`execution_id`) in the evidence dict.

**RB-2 — Tool-only / no-ArtifactSpec contract completes with no declared artifact (MEDIUM).**
A `StageContract(required_tools=("generate_image",))` with no `outputs` and a real output file in `tool_evidence` evaluates to `COMPLETE`. `validate_tool_evidence` checks existence/non-emptiness only (no magic bytes, no hash) because it does not consult `verify_evidence`. Combined with RB-1, a text file as a "tool output" passes.
- *Fix:* require at least one required `ArtifactSpec` for completion, or run `verify_evidence` on tool outputs inside `validate_tool_evidence`.

**RB-3 — `min_bytes=0` allows empty files for `kind="file"` (LOW).**
`ArtifactSpec(name, path, kind="file", min_bytes=0)` on an empty file returns no errors. (Markdown/JSON/audio/video/image kinds still catch empties via content/magic checks.)
- *Fix:* enforce `min_bytes >= 1` in `ArtifactSpec` (or in `validate_artifact`).

**RB-4 — Face-conflict detection remains narrow (HIGH, fix claimed but not implemented).**
`detect_face_policy_conflict` uses exact-phrase substring lists. Confirmed misses: `"face visible. blank face."`, `"shows face. blank face."`, `"face-visible. featureless model required."`, `"face visible character. faceless model."`. Only phrasings containing `"visible face"` (not `"face visible"`) plus `"blank face"`/`"no face"`/`"featureless face"`/`"faceless channel"`/`"no eyes, nose or mouth"` trigger. The claimed token-based broadening was not applied.
- *Fix:* implement the token-based detection as claimed (tokenize on face-related terms; conflict if any face-visible token and any faceless/blank/featureless token co-occur).

**RB-5 — Unapproved external action patterns still have gaps (MEDIUM).**
Confirmed misses: `"sent a DM to users"`, `"commented on post"`, `"merged branch to main"`, `"activated link"`, `"shared"` (alone), `"link activated"` is caught but `"activated link"` is not. Patterns are phrase-specific and order-sensitive.
- *Fix:* broaden to token/lemma sets (e.g. any of {publish, post, share, dm, message, merge, activate, spend} combined with an object or success verb).

**RB-6 — Character manifest asset existence is shallow (LOW).**
`validate_character_asset_manifest(..., root=)` checks `is_file()` only — empty files, text files renamed `.png`, and hash mismatches pass. Also skipped entirely when `root=None` (as in `evaluate_creative_delivery` when manifest is provided? No — root is passed by `evaluate_stage`).
- *Fix:* check non-empty size and (for images) magic bytes/hash when `root` is provided.

**RB-7 — Structured QA fake pass passes with minimal fields (MEDIUM).**
`validate_structured_qa_result({"status":"PASS","score":99,"timestamp":"..."})` returns `[]`. There is no verification that the QA was produced by an independent agent or that the score reflects actual findings; `run_shark_contracts` trusts any `qa_result.json` on disk. Provenance is not checked.
- *Fix:* require `reviewer`, `findings` (even if empty list is allowed, hash the QA file and record in ledger) and correlate with an independent-agent execution record.

### Residual (design-level, not new)
- **Context check is vacuous** (RB from V1, still present): `run_shark_contracts` builds context from `owner_requirements.json` *plus* artifacts, and `validate_context_has_requirements` checks anchor substrings against that context. Because the requirements file itself contains every anchor, the check cannot fail as long as the requirements file loads. The requirement gate is effectively not a gate.
- **Stray `PYEOF` token** at the end of `run_shark_contracts.py` makes `import boss_agent.run_shark_contracts` raise `NameError` (module runs fine as `__main__` because `SystemExit` from `main()` unwinds before reaching the token). This breaks programmatic import and any test that imports the module.
- **Face conflict returns FAILED, not BLOCKED**: `evaluate_stage` classifies the conflict error as `FAILED` (error text lacks "blocked"/"missing"). Per owner-requirement semantics (OR-008) an unresolved policy conflict should be `BLOCKED`.
- **Magic bytes are coarse**: a 3-byte all-zero file passes the video check (`header[:4] == b"\x00\x00\x00"` with a 3-byte header); `RIFF` is accepted for video/audio/image interchangeably. Not a practical bypass but worth tightening.
- **`evaluate_creative_delivery` has no independent QA** and no character asset existence check at the runner level (it passes `root` to `evaluate_stage`, which passes it to the manifest validator, so asset existence IS checked when `character_manifest` is provided — verified).

## 5. What is NOT a bypass (verified)

- Text-only agent output → not `COMPLETE` (verified, unchanged).
- Empty contract guard now blocks requirements-only contracts (verified, Fix 1).
- Tool success with empty output file → caught (verified).
- Fake `PASS` character manifest without assets/flags → caught (verified).
- Hash tampering after recording → caught by `verify_evidence` (verified).
- Fabricated metrics / fake completion claims → caught (verified).
- Structured QA `FAIL`/`BLOCKED` without findings → rejected (verified).
- Real run path (`run_shark_contracts`) now verifies ledger records and rejects prose QA (verified).

## 6. Prioritized remaining defects

1. **High:** Implement the claimed face-conflict broadening (RB-4) — currently unimplemented.
2. **High:** Close RB-1 — verify tool evidence against the ledger at the `evaluate_stage` primitive, not only in `run_shark_contracts`.
3. **High:** Remove the stray `PYEOF` token so the module is importable.
4. **Medium:** Broaden unapproved external action patterns (RB-5).
5. **Medium:** Make the context/requirement check meaningful (don't seed context with the requirements themselves).
6. **Medium:** Correlate structured QA with an independent-agent execution record (RB-7).
7. **Medium:** Run `verify_evidence` on tool outputs in `validate_tool_evidence` (RB-2).
8. **Low:** Enforce `min_bytes >= 1` (RB-3) and non-empty + magic bytes for character assets (RB-6).
9. **Low:** Classify unresolved face-policy conflict as `BLOCKED` rather than `FAILED`.
10. **Low:** Tighten magic-byte checks for short files and RIFF cross-type acceptance.

## 7. Verdict

**FAIL (with substantial partial credit).**

Reasons:
- One of the 10 claimed fixes (face-conflict broadening) is **not implemented at all**, and several others leave primitive-level bypasses open (RB-1, RB-2, RB-7).
- A stray `PYEOF` token breaks module import.
- The real run path is now genuinely stricter (A–D complete, E–H failed for legitimate reasons) and the worst V1 bypasses (text-only completion, fabricated tool evidence on the run path, empty-file tool claims, prose QA) are closed.

Progress since V1: V1 found 15 bypasses + 10 defects; V2 confirms fixes closed 11 of those, but 7 new/partial bypasses remain and 1 claimed fix is unimplemented. Phase 1 should still be considered **not complete** until RB-1, RB-4, and the import defect are resolved.

## 8. Evidence files (probe scripts)

All probes executed from `%TEMP%\opencode\`:
- `probe_v2.py` — verification of all 10 claimed fixes + real run evaluation.
- `probe_v2b.py` — re-bypass attempts (RB-1 … RB-9 variants).

Key result lines are inlined in §2 and §4. No repository source was modified by this audit. (Working-tree change to `tests/test_task_contracts.py` predates this audit and reflects the magic-byte test updates; it was not touched by the auditor.)
