# Architecture

Product intent and long-term invariants live in `PRODUCT.md` and `constitution.md`. This file describes the current implementation.

Skill Engineering has three layers.

The [product design decision](adr/0014-product-design.md) keeps one Skill entry point. Discovery derives the conversation from available evidence and chooses deliverables independently. Design projects the existing Brief and mini governance into a user review. The optional portable renderer checks coverage before authoring. It cannot approve writes or prove semantic quality. The host compares the reviewed business summary on resume, while Native or maintenance plans bind actual files per target. See the [execution diagram](guides/skill-engineering-execution-architecture.md).

Versioned architecture direction:

- `0.1.x` supplies the local deterministic lifecycle baseline.
- `1.0` freezes the CLI/JSON/contract/release evidence interfaces.
- `1.1` adds the Native Authoring Kernel inside the Agent Skill package: Authoring Brief, complete candidate generation, Content Completion Gate, creation review, and host adapters; the Python core remains the advanced/CI surface, not a prerequisite for core creation.
- `2.0` adds a separate Blueprint/IR fact layer and Architecture Guardian checks; it does not replace Doctor or Agent Skill Hub.

## Two entry flows

New capability discovery and existing-project development are different flows.

```text
new request
  -> inspect existing capabilities
  -> clarify one decision-changing question at a time
  -> compare artifact approaches
  -> decide whether a Skill is needed
  -> architecture and governance

existing Skill project
  -> read Product / Architecture / current version and Sprint
  -> resume the approved lifecycle
```

Mini Product / mini Spec / mini Plan are downstream of the artifact decision for every new Skill request. Full Product and version management remain downstream of the artifact decision for complex, production, commercial, or multi-version Skill work; they are also an entrypoint when resuming an already-established Skill product.

## Conversational layer

`skills/skill-engineering/` is the Agent-facing entry. It routes user intent, loads only the needed reference or stage instructions, and stops at approval boundaries.

Since 1.1 it also carries the Native Authoring Kernel: `references/authoring-brief.md` (fourteen-field contract), complete candidate generation rules, portable checkers (`scripts/content_gate.py`, `scripts/skill_self_test.py`, stdlib-only), the creation review flow (`references/creation-review.md`), and host adapters (`references/host-adapters/`). Core creation no longer depends on an external Creator or the Python CLI.

It does not duplicate deterministic implementation in prose. Commands delegate to the Python core.

Default human output is rendered through `UserFeedback`: result, real-world impact, one next action, and an explicit decision only when approval is required. Internal IDs, fingerprints, state enums, and raw records remain in JSON for automation, audit, and recovery instead of appearing as the user-facing conclusion.

## Deterministic core

`src/skill_engineering/` owns:

- decision and local Skill discovery;
- scaffold plans;
- static lint and type-aware Doctor;
- deterministic baseline/holdout evaluation;
- maintenance plans, complexity deltas, verification, history, and undo;
- run evidence, evolution proposals, isolated candidates, Pareto selection, immutable versions, and release records.

Local state lives under `.skill-engineering/` in the selected root. Plans and records are versioned JSON with fingerprints and drift checks.

## External integrations

The host Agent generates candidate content inside an isolated CandidateJob workspace. It does not receive holdout assertions or baseline scores.

Agent Skill Hub remains the owner of registry, Profile, Adapter, Global, and multi-project distribution. Skill Engineering only creates a narrow project Canary during a release.

Python CLI packaging and Agent Skill exposure are separate delivery surfaces. Installing the package does not expose `skills/skill-engineering/`, and installing the Agent Skill does not install Python dependencies. Project-only exposure is the default; Profile/Global distribution remains an Agent Skill Hub responsibility.

## Release flow

```text
validated candidate
  -> immutable version
  -> automatic Shadow pointer
  -> Canary or Active plan
  -> explicit approval
  -> apply
  -> verify
  -> rollback when safe
```

Active updates reuse the same preview-first maintenance engine. Canary links are owned by their change record and are removed only when they have not drifted.

## Self-hosted governance

Repository development is managed as a product lifecycle around the three runtime layers:

```text
Product / Constitution
  -> Roadmap / Backlog / Sprint
  -> Spec / Plan / ADR
  -> isolated candidate
  -> maintenance plan
  -> tests and evidence
  -> version / changelog / release decision
```

Every generated Skill receives a lightweight Mini Governance Record with a Boundary Contract and behavior-test matrix. Simple Skills stay minimal at the candidate-file level; production and commercial Skills progressively adopt the full artifacts justified by their risk and expected lifetime. Maintenance plans must also declare a bounded convergence gate so structural debt cannot create an endless inspection loop.

## Maintenance architecture review (unreleased)

The locally implemented [maintenance review increment](specs/2026-10-29-maintenance-architecture-review-spec.md) adds an internal stage, not another top-level Skill. `architecture_review.py` validates declarations using measured effective-candidate fingerprints/metrics and existing maintenance history. Its report belongs to the existing `preflight` snapshot and plan hash; no new BuildPlan fields or write engine are introduced. Only verified whole-review records become cumulative baselines. Debt retains stable IDs, and same-second history uses fingerprint causality or explicitly requires review when ambiguous. The [mandatory write policy](specs/2026-10-29-mandatory-architecture-review-spec.md) now blocks missing declarations in preview and rejects old unreviewed plans before write. Apply validates the frozen snapshot and recomputes the effective fingerprint; Active releases provide the same review input. Historical loading, Verify and Undo remain compatible without rewriting hashes. Cumulative debt validates all entries without applying the single-declaration item limit. See the [write-policy decision](adr/0011-mandatory-maintenance-architecture-review.md) and [current validation](testing/2026-10-29-mandatory-architecture-review.md). This declaration gate does not prove semantic or behavioral utility. See [ADR 0010](adr/0010-internal-maintenance-architecture-review.md), the [implementation plan](plans/2026-10-29-maintenance-architecture-review-plan.md), and [validation evidence](testing/2026-10-29-maintenance-architecture-review.md).

## Intent-first activation (unreleased)

The [activation increment](specs/2026-10-29-implicit-skill-activation-spec.md) front-loads create/maintain/inspect intent and the Agent Skill object in discovery metadata. A single activation-routing reference handles contextual ellipsis, missing-object clarification and negative neighbors, then returns to existing lifecycle routes. No priority key, alias, semantic classifier, global configuration or replacement execution engine is introduced. Native Codex trials validate actual root-body reads; declaration, static readiness and sampled routing evidence stay separate. See the [decision](adr/0012-intent-first-skill-activation.md) and [verification](testing/2026-10-29-implicit-skill-activation.md).

## 2.0 Blueprint boundary

The first 2.0 slice introduces a versioned, read-only Blueprint/IR with three axes: component role, execution topology, and governance level. Inventory may report `unknown` or `legacy`; it must not invent missing facts. Guardian findings become preview inputs for `create`/`improve`, while existing immutable plans, approval, postflight, verify, and undo remain the write boundary.

## Creation flow

```text
create parameters
  -> immutable BuildPlan preview
  -> create --plan ID --apply
  -> plan hash + target fingerprint check
  -> planned files only
  -> lint + team Doctor structural postflight
  -> cleanup on structural failure
  -> optional production Doctor readiness report
```

A production scaffold may be structurally correct while still missing real behavioral evidence. That state is reported as incomplete, not as a failed scaffold and not as production-ready.

## Confirmed boundary evidence (unreleased)

The [boundary increment](specs/2026-10-29-skill-boundary-confirmation-spec.md) retains Brief business fields and freezes explicit confirmation alongside new Native previews. Maintenance places `boundary_review` beside `architecture_review` in the existing preflight/hash. Changed scope needs current confirmation and capability-based candidate-text checks; unchanged scope keeps historical confirmation unknown. Legacy valid plans retain their lifecycle, without upgrading unknown evidence.

`boundary_policy.py` is stdlib-only canonical code; the Skill-only generated copy is byte-identical and tested. New snapshots revalidate the actual effective tree. Labels and fingerprints are local process evidence, not human authentication or runtime utility. See [ADR0013](adr/0013-confirmed-boundaries-and-behavior-policy.md) and [validation](testing/2026-10-29-skill-boundary-confirmation.md).
