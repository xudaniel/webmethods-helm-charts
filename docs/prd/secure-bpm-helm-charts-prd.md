# PRD: Secure, Upgrade-Safe webMethods BPM on Kubernetes (Helm Charts Fork)

| | |
|---|---|
| **Owner** | Daniel Xu (Product Manager) |
| **Status** | `fork-v1.0.0`, `fork-v1.1.0` and `fork-v1.2.0` shipped (2026-12-05); live-cluster verification and fork-v1.3.0 (confidence) next |
| **Repository** | `xudaniel/webmethods-helm-charts` (personal fork of `IBM/webmethods-helm-charts`) |
| **Last updated** | 2026-12-05 |

## 1. Summary

The upstream webMethods Helm charts deploy each component (Microservices Runtime, My webMethods Server, Universal Messaging and others) on its own. The repository is published as open source with no commitment to ongoing maintenance. Customers who run **webMethods BPM**, where Microservices Runtime acts as the Process Engine together with MWS, UM and a database, must assemble that stack themselves. In production they repeatedly hit the same problems: plaintext passwords, root containers that restricted clusters reject, and Process Engine failures after `helm upgrade`.

This fork turns the BPM path into a **secure, restricted-cluster-ready, upgrade-safe deployment with a predictable release process**. The goal is that a platform team can stand up and upgrade a BPM stack on Kubernetes without having to reverse-engineer chart internals.

## 2. Problem statement

| # | Problem | Impact |
|---|---------|--------|
| P1 | Passwords are written into ConfigMaps or values files | Credentials end up in Git and logs, cannot be rotated, and fail security review |
| P2 | Root init containers and missing `securityContext` | Pods are rejected by OpenShift SCC and restricted Pod Security |
| P3 | Charts ignored a pre-created Secret (MWS `secretName`) | Teams cannot use their own secret management (Vault, External Secrets, Sealed Secrets) |
| P4 | Process Engine UM topics are created only at first install | `helm upgrade` or a UM rebuild leaves the Process Engine broken |
| P5 | Replicas share the same JMS `clientID` / `CLIENTPREFIX` | Scaling the Process Engine beyond one replica causes connection conflicts |
| P6 | Chart defects (invalid ingress YAML, NOTES.txt crash) and no working CI | Installs fail on common settings, and regressions are not caught |
| P7 | No single documented BPM deployment path | Every customer rebuilds the same stack, with long and error-prone onboarding |

## 3. Target users

- **Platform / DevOps engineer** who installs and upgrades webMethods on Kubernetes or OpenShift. Needs secure defaults, clear prerequisites and upgrades that just work.
- **Security reviewer** who must approve the deployment. Needs no plaintext credentials, non-root containers and documented rotation.
- **Solution architect / presales** who demonstrates BPM on Kubernetes. Needs a repeatable reference stack.
- **Chart maintainer** (this fork). Needs fast feedback in CI and a clear release process.

## 4. Goals and non-goals

**Goals**

1. A production-oriented BPM deployment with no plaintext credentials in Git, ConfigMaps or rendered manifests.
2. Installs cleanly on OpenShift and restricted Pod Security without manual patching.
3. `helm upgrade` is safe for the Process Engine: required UM topics always exist afterwards.
4. Horizontal scaling of the Process Engine with a unique messaging identity per pod.
5. Every chart passes lint and render tests on every change; releases are versioned and documented.

**Non-goals**

- Replacing IBM product documentation or supported installation methods.
- Building or redistributing product container images.
- Managed database or UM provisioning; these are referenced as prerequisites.
- Hardening non-BPM components (API Gateway, API Control Plane) beyond keeping them lint-clean. These are candidates for later phases.

## 5. Success metrics

| Metric | Baseline (upstream base) | Target |
|--------|--------------------------|--------|
| Charts passing `helm lint` | 5 / 8 | **8 / 8** ✅ (achieved in fork-v1.0.0) |
| Plaintext passwords in rendered BPM manifests | Present | **0** ✅ for the secure Process Engine and MWS path |
| Root containers in the restricted BPM values | Yes | **0** ✅ |
| Process Engine topics present after `helm upgrade` | Not guaranteed | **100%**, with failures surfaced ✅ fork-v1.2.0 (render-tested) |
| Process Engine replicas with a unique `clientID` | 0 | **All replicas** ✅ fork-v1.2.0 (render-tested) |
| Time to first working BPM stack, following the docs | Not measured | **< 60 minutes** on a fresh cluster (to be measured) |
| CI runs on pull requests | None (no runner) | **Every PR** ✅ |

## 6. Requirements

Priority: **P0** = must have for production, **P1** = needed for reliability at scale, **P2** = experience.

| ID | Requirement | Priority | Status |
|----|-------------|----------|--------|
| R1 | All Process Engine JDBC and MWS admin passwords are read from a Kubernetes Secret (`$secret{}`); none appear in values or ConfigMaps | P0 | ✅ fork-v1.0.0 |
| R2 | MWS uses an existing Secret named by `mws.secretName`, falling back to the default name | P0 | ✅ fork-v1.0.0 |
| R3 | Documented password rotation procedure | P0 | ✅ fork-v1.0.0 |
| R4 | Restricted / OpenShift values: non-root UID, `fsGroup`, all capabilities dropped, `RuntimeDefault` seccomp, no root init containers | P0 | ✅ fork-v1.0.0 |
| R5 | UM topic Job runs on install **and** upgrade and tolerates existing topics | P1 | ✅ fork-v1.0.0 |
| R6 | UM topic Job **fails visibly** on real errors (UM unreachable, authentication failure) while still accepting "already exists" | P1 | ✅ fork-v1.2.0 (render-tested; live UM test pending) |
| R7 | StatefulSet Process Engine with a per-pod unique `clientID` / `CLIENTPREFIX` (for example derived from the pod name) | P1 | ✅ fork-v1.2.0 (downward API + `$env{}`; live MSR test pending) |
| R8 | All charts pass `helm lint`; ingress renders valid YAML; MWS installs with ingress disabled | P0 | ✅ fork-v1.0.0 |
| R9 | CI on GitHub-hosted runners: lint and template for all charts plus the BPM examples on every push and PR | P0 | ✅ fork-v1.0.0 |
| R10 | Release pipeline publishes charts to the fork's own Helm repository; versioned releases with notes | P1 | ✅ fork-v1.0.0 (GitHub Pages must be enabled) |
| R11 | Sync with upstream (Gateway API / HTTPRoute, LoadBalancer source ranges, documentation fixes) without regressing R1–R10 | P1 | ✅ fork-v1.1.0 |
| R12 | `values.schema.json` for MSR, MWS and UM so invalid values fail at install time | P2 | 🔜 fork-v1.3.0 |
| R13 | One-command BPM install: an umbrella chart (Process Engine + MWS + UM + DB init) with secure defaults | P2 | 🔜 Phase 3 |
| R14 | CI install test on a real cluster (kind): install, then upgrade, then verify topics and pod readiness | P1 | 🔜 fork-v1.3.0 |
| R15 | Serve the `common` library dependency from this fork instead of `ibm.github.io` | P2 | ✅ fork-v1.1.0 (from the fork's Helm repository) |
| R16 | Move API Control Plane default passwords from ConfigMaps to Secrets | P2 | 🔜 Later |

## 7. Release plan

| Release | Theme | Scope |
|---------|-------|-------|
| **fork-v1.0.0** (shipped 2026-12-05) | Secure BPM baseline | R1–R5, R8–R10 |
| **fork-v1.1.0** (shipped 2026-12-05) | Upstream sync and self-hosted dependencies | R11, R15; chart versions at or above upstream; immutable publishing |
| **fork-v1.2.0** (shipped 2026-12-05) | Upgrade-safe, scalable Process Engine | R6, R7; example tests in CI |
| **fork-v1.3.0** | Confidence | R12, R14 |
| **fork-v2.0.0** | One-command BPM | R13. MAJOR because install structure and values layout change |

Versioning rules are in [docs/RELEASING.md](../RELEASING.md).

## 8. Risks and dependencies

| Risk | Mitigation |
|------|------------|
| Upstream keeps moving (21 commits ahead at fork-v1.0.0; synced again in fork-v1.1.0), so merges get harder and chart versions fall behind | Sync regularly (R11); keep fork changes small and isolated; consider contributing fixes upstream |
| Chart version numbers overlap with upstream's numbering | Separate Helm repo name (`webmethods-xu`); after each sync, fork versions ≥ upstream versions |
| The `common` dependency was hosted by upstream | Done in fork-v1.1.0: served from the fork's Helm repository (R15) |
| Product behavior (UM tools, `$secret{}` resolution) differs by product version (10.15 vs 11.x) | Document tested versions; add install tests (R14) |
| The upstream repository has no maintenance commitment | Decide the long-term ownership path (see open questions) |

## 9. Open questions

1. Should the fixes in fork-v1.0.0 (lint, MWS `secretName`, NOTES.txt) be proposed upstream as pull requests?
2. Is per-pod `clientID` derivation supported natively by the Process Engine configuration, or does it need an init step?
3. Which product versions are in scope for Phase 2 testing: 10.15 only, or 11.x as well?
4. Who owns these charts long term, given the upstream repository's no-maintenance disclaimer?
