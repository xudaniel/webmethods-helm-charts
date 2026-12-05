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
- [x] Move Process Engine / MSR example passwords from ConfigMap to Secret
- [x] Make MWS chart correctly honor `mws.secretName`
- [x] Provide secure values examples
- [x] Document password rotation path

### Phase 2 – Restricted / OpenShift Compatibility (P0)
- [x] Document avoidance of root busybox
- [x] Add securityContext examples
- [x] Provide OpenShift-friendly values

### Phase 3 – Process Engine Lifecycle Correctness (P1)
- [x] Make UM topic creation resilient (post-install + post-upgrade)
- [x] StatefulSet example → `microservicesruntime/examples/process-engine-stateful-secure/`
- [ ] **Per-pod unique clientID / CLIENTPREFIX** (example still renders the same IDs for every replica; planned for fork-v1.1.0)
- [x] PERestartTopic handled in resilient Job
- [ ] Topic Job should fail on real UM errors (currently always exits 0; planned for fork-v1.1.0)

### Phase 4 – Example Hardening
- [x] Combined secure-bpm guidance
- [x] Main README updated

## Progress Notes
- 2026-12-05: Released **fork-v1.0.0**. See `docs/releases/fork-v1.0.0.md` and `docs/prd/secure-bpm-helm-charts-prd.md`.
- 2026-12-05: Added `process-engine-stateful-secure` example (statefulSet: true + secure secrets + restricted context).

---
*Personal fork hardening of the BPM deployment path.*
