# Changelog (xudaniel fork)

All notable changes to this fork. Versioning follows [docs/RELEASING.md](docs/RELEASING.md). Upstream IBM changes are not listed here.

## [Unreleased] - planned fork-v1.1.0

### Upstream sync
- Merged IBM `main` @ `a01cfb3` (2026-12-04); new upstream base for the next release.
- Gained from upstream: Kubernetes Gateway API / HTTPRoute support (MSR, MWS, UM, Developer Portal), LoadBalancer source ranges, Developer Portal Elasticsearch env setting, documentation link fixes.
- Chart versions now at or above upstream: mywebmethodsserver **1.4.1**, developerportal **1.1.1**, universalmessaging **1.5.1**, microservicesruntime 1.6.0, apigateway 3.16.0.

### Note on a version collision
- fork-v1.0.0 published universalmessaging **1.4.5** (appVersion fix only). Upstream later used 1.4.5 for a different change (LoadBalancer source ranges). The two 1.4.5 packages differ; prefer 1.5.1, which contains both. This is why docs/RELEASING.md requires fork versions to be ≥ upstream after each sync.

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

[fork-v1.0.0]: https://github.com/xudaniel/webmethods-helm-charts/releases/tag/fork-v1.0.0
