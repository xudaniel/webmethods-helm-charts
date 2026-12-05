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
- [x] Move Process Engine / MSR example passwords from ConfigMap to Secret → see `microservicesruntime/examples/process-engine-secure/`
- [ ] Make MWS chart correctly honor `mws.secretName` / external secret (partial support already exists for JDBC)
- [x] Provide `values-secure.yaml` examples for MSR / Process Engine
- [x] Document password rotation path (in the secure example README)

### Phase 2 – Restricted / OpenShift Compatibility (P0)
- [ ] Replace root busybox init containers with non-root alternatives or make them optional
- [x] Add `securityContext` examples (`runAsNonRoot`, `runAsUser`, `fsGroup`) — included in process-engine-secure
- [ ] Provide OpenShift-friendly values file

### Phase 3 – Process Engine Lifecycle Correctness (P1)
- [ ] Make UM topic creation idempotent (repeatable Job with existence check)
- [ ] Generate unique clientID / client prefix per replica
- [ ] Fix PERestartTopic reliability

### Phase 4 – Example Hardening
- [ ] Add `examples/secure-bpm/` with combined MSR (Process Engine) + MWS + UM secure values
- [ ] Update main README to point to the secure path

## Branch Strategy (in this fork)
- `fix/secret-management-baseline` (currently working on main for speed; can move later)
- `fix/restricted-environment`
- `fix/process-engine-correctness`
- `examples/secure-bpm-stack`

## Progress Notes
- 2026-12-05: Added `microservicesruntime/examples/process-engine-secure/` with `$secret{}` references + restricted securityContext.

## Next Immediate Actions
1. Improve MWS external secret handling / documentation
2. Make the PE UM topic Job idempotent
3. Add combined secure-bpm example

---
*Created in personal fork for product-manager driven hardening of the BPM deployment path.*
