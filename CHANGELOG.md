# Changelog (xudaniel fork)

All notable changes to this fork. Versioning follows [docs/RELEASING.md](docs/RELEASING.md). Upstream IBM changes are not listed here.

## [fork-v1.2.0] - 2026-12-05: Upgrade-Safe, Scalable Process Engine

Upstream base unchanged (`a01cfb3`). Full notes: [docs/releases/fork-v1.2.0.md](docs/releases/fork-v1.2.0.md).

### Charts
- No chart version changes (examples, tests and CI only)

### Changed
- `process-engine-stateful-secure`: per-pod unique `CLIENTPREFIX` / `clientID` from the pod name (downward API + `$env{}`)
- Secure Process Engine examples: the UM topic Job verifies topics with `GetChannelInfo` and fails if one is missing (`STRICT_TOPIC_CHECK`, default `true`)

### Added
- `tests/test_process_engine_examples.py` (28 checks) in the lint/test workflow

### Upgrade notes
- Client IDs change from the release name to per-pod names; check UM for leftover durables
- The topic Job can now fail install/upgrade when UM is unreachable

### Known issues
- Not yet verified against a running MSR / UM (`$env{}` on these keys; `GetChannelInfo` exit code)

## [fork-v1.1.0] - 2026-12-05: Upstream Sync and Self-Hosted Dependencies

Upstream base: `IBM/webmethods-helm-charts` @ `a01cfb3` (2026-12-04). Full notes: [docs/releases/fork-v1.1.0.md](docs/releases/fork-v1.1.0.md).

### Charts
- mywebmethodsserver **1.4.2**, developerportal **1.1.2**, universalmessaging **1.5.2**, microservicesruntime **1.6.1**, apigateway **3.16.1**, apicontrolplane **1.2.1**, apianalyticstore **1.0.1**; common 2.0.0 unchanged
- Intermediate builds 1.4.1 / 1.1.1 / 1.5.1 / 1.6.0 / 3.16.0 were published when #5 merged and are superseded

### Added (from upstream)
- Kubernetes Gateway API (Gateway / HTTPRoute) support and examples for MSR, MWS, UM, Developer Portal
- LoadBalancer source ranges; Developer Portal Elasticsearch env setting; documentation link fixes

### Changed
- `common` dependency downloaded from this fork's Helm repository (same pinned versions, identical content)
- Release workflow never overwrites an already published chart version

### Note on a version collision
- fork-v1.0.0 published universalmessaging **1.4.5** (appVersion fix only). Upstream later used 1.4.5 for a different change (LoadBalancer source ranges). Use **1.5.2**, which contains both.

### Known issues
- Process Engine `clientID` / `CLIENTPREFIX` not yet unique per StatefulSet pod (fork-v1.2.0)
- UM topic Job always exits 0 (fork-v1.2.0)

## [fork-v1.0.0] - 2026-12-05: Secure BPM Baseline

Upstream base: `IBM/webmethods-helm-charts` @ `be4d183` (2026-11-25). Full notes: [docs/releases/fork-v1.0.0.md](docs/releases/fork-v1.0.0.md).

### Charts
- mywebmethodsserver **1.3.2**: honor `mws.secretName`; fix invalid ingress YAML; fix NOTES.txt crash when ingress is disabled
- developerportal **1.0.5**: fix invalid ingress YAML
- universalmessaging **1.4.5**: `appVersion` as string

### Added
- Secure Process Engine examples (`process-engine-secure`, `process-engine-stateful-secure`), the secure BPM stack guide and restricted / OpenShift values
- UM topic Job on `post-install` and `post-upgrade` in the secure Process Engine examples
- Security & reliability roadmap, release specification, PRD

### Changed
- CI/CD on GitHub-hosted runners; lint and template for all charts plus the BPM examples on every push and PR
- Charts publish to `https://xudaniel.github.io/webmethods-helm-charts/charts`; README points to this fork

### Known issues
- Process Engine `clientID` / `CLIENTPREFIX` are not yet unique per StatefulSet pod
- The UM topic Job always exits 0, so check the Job log
- 21 commits behind upstream `main`

[fork-v1.2.0]: https://github.com/xudaniel/webmethods-helm-charts/releases/tag/fork-v1.2.0
[fork-v1.1.0]: https://github.com/xudaniel/webmethods-helm-charts/releases/tag/fork-v1.1.0
[fork-v1.0.0]: https://github.com/xudaniel/webmethods-helm-charts/releases/tag/fork-v1.0.0
