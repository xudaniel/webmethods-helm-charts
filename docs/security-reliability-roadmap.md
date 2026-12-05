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
- [ ] Move Process Engine / MSR example passwords from ConfigMap to Secret
- [ ] Make MWS chart correctly honor `mws.secretName` / external secret
- [ ] Provide `values-secure.yaml` examples for both
- [ ] Document password rotation path

### Phase 2 – Restricted / OpenShift Compatibility (P0)
- [ ] Replace root busybox init containers with non-root alternatives or make them optional
- [ ] Add `securityContext` examples (`runAsNonRoot`, `runAsUser`, `fsGroup`)
- [ ] Provide OpenShift-friendly values file

### Phase 3 – Process Engine Lifecycle Correctness (P1)
- [ ] Make UM topic creation idempotent (repeatable Job with existence check)
- [ ] Generate unique clientID / client prefix per replica
- [ ] Fix PERestartTopic reliability

### Phase 4 – Example Hardening
- [ ] Add `examples/secure-bpm/` with combined MSR (Process Engine) + MWS + UM secure values
- [ ] Update main README to point to the secure path

## Branch Strategy (in this fork)
- `fix/secret-management-baseline`
- `fix/restricted-environment`
- `fix/process-engine-correctness`
- `examples/secure-bpm-stack`

## Next Immediate Actions
1. Inspect current MSR / Process Engine and MWS secret handling
2. Implement Phase 1 changes on dedicated branches
3. Add validation notes / minimal test values

---
*Created in personal fork for product-manager driven hardening of the BPM deployment path.*
