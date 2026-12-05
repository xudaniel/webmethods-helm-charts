# Security & Reliability Roadmap (Approach A)

Personal fork tracking for systematic cleanup of security and reliability issues, with priority on BPM / Process Engine (MSR) deployments.

**Scope**: Work only in this fork (`xudaniel/webmethods-helm-charts`). Upstream PRs later if desired.

## Priority Classification

### P0 – Production Blockers (do first)
- Passwords / credentials baked into images or written into ConfigMaps (cannot rotate, appear in git/logs)
- Hardcoded root containers / init containers that fail on restricted / OpenShift SCC
- `secretName` values ignored by charts
- Special characters in passwords break YAML parsing

### P1 – Correctness / Reliability
- Process Engine UM topics created only on post-install (fail on `helm upgrade`)
- Shared clientID / client prefix across replicas
- PERestartTopic creation failures

### P2 – Experience & Compatibility
- Ingress annotation issues
- NOTES.txt crashes when ingress is disabled
- Air-gapped / offline install polish

## Implementation Plan (this fork)

### Phase 1 – Secret Management Baseline (P0)
- [x] Move Process Engine / MSR example passwords from ConfigMap to Secret → `microservicesruntime/examples/process-engine-secure/`
- [x] Make MWS chart correctly honor `mws.secretName` / external secret (fixed in statefulset.yaml)
- [x] Provide `values-secure.yaml` examples for MSR / Process Engine
- [x] Document password rotation path

### Phase 2 – Restricted / OpenShift Compatibility (P0)
- [x] Document how to avoid root busybox (use fsGroup / SCC; see restricted example)
- [x] Add `securityContext` examples (`runAsNonRoot`, `runAsUser`, `fsGroup`)
- [x] Provide OpenShift-friendly values file → `examples/restricted-openshift/`

### Phase 3 – Process Engine Lifecycle Correctness (P1)
- [x] Make UM topic creation more resilient (post-install + post-upgrade, non-fatal on existing topics)
- [x] Improve clientID uniqueness guidance (prefer StatefulSet; differentiated aliases in example)
- [x] PERestartTopic handled in the same resilient Job

### Phase 4 – Example Hardening
- [x] Add `examples/secure-bpm/` with combined MSR + MWS guidance
- [x] Update main README to point to the secure path

## Branch Strategy (in this fork)
Changes currently on `main` for speed of iteration in the personal fork. Can be split into feature branches later if needed for upstream PRs.

## Progress Notes
- 2026-12-05: Added secure PE example with `$secret{}` + restricted securityContext.
- 2026-12-05: Fixed MWS to honor `mws.secretName`.
- 2026-12-05: Made PE topic Job resilient across upgrades.
- 2026-12-05: Added combined secure-bpm guidance and restricted values.

## Remaining nice-to-haves (P2 / polish)
- Fully eliminate busybox init in MWS by making ownership change optional or using a non-root image.
- Add more automated validation (helm unittest / lint in CI).

---
*Personal fork hardening of the BPM deployment path, driven from product management perspective.*
