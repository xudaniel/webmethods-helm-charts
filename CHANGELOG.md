# Changelog (xudaniel fork)

All notable changes to this fork. Versioning follows [docs/RELEASING.md](docs/RELEASING.md). Upstream IBM changes are not listed here.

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
