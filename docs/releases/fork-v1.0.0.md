# fork-v1.0.0: Secure BPM Baseline

| | |
|---|---|
| **Release** | `fork-v1.0.0` |
| **Date** | 2026-12-05 |
| **Repository** | [xudaniel/webmethods-helm-charts](https://github.com/xudaniel/webmethods-helm-charts) (fork only, not an IBM release) |
| **Upstream base** | `IBM/webmethods-helm-charts` @ `be4d183` (2026-11-25) |
| **Helm repository** | `https://xudaniel.github.io/webmethods-helm-charts/charts` |
| **Versioning** | See [docs/RELEASING.md](../RELEASING.md) |

## Highlights

- **A secure deployment path for webMethods BPM / Process Engine.** Passwords come from Kubernetes Secrets instead of ConfigMaps, containers run as non-root, and there are ready-to-use values for OpenShift and other restricted clusters.
- **Every chart passes `helm lint`.** Before this release, 3 of 8 charts failed. My webMethods Server can now be installed with ingress disabled.
- **Working CI/CD on the fork.** Every push and pull request is linted and test-rendered. Merges to `main` publish the charts to this fork's own Helm repository.

## Chart versions in this release

| Chart | Upstream base | fork-v1.0.0 | Change |
|-------|---------------|-------------|--------|
| mywebmethodsserver | 1.3.1 | **1.3.2** | Honors `mws.secretName`; ingress YAML fix; NOTES.txt crash fix |
| developerportal | 1.0.4 | **1.0.5** | Ingress YAML fix |
| universalmessaging | 1.4.4 | **1.4.5** | `appVersion` is now a string |
| microservicesruntime | 1.5.1 | 1.5.1 | Unchanged chart; new secure Process Engine examples |
| apigateway | 3.14.0 | 3.14.0 | Unchanged |
| apicontrolplane | 1.2.0 | 1.2.0 | Unchanged |
| apianalyticstore | 1.0.0 | 1.0.0 | Docs links only |
| common (library) | 2.0.0 | 2.0.0 | Unchanged |

## Fixes

- **mywebmethodsserver: `mws.secretName` was ignored.** The StatefulSet always referenced `<release>-mws-secrets`, so a pre-created Secret for JDBC credentials could not be used. The chart now uses `mws.secretName` when it is set and falls back to the old name otherwise. *(e539c70)*
- **mywebmethodsserver: install failed when ingress was disabled.** `NOTES.txt` called helper templates that do not exist. It now uses `common.names.*`. Verified for ClusterIP, NodePort and LoadBalancer services. *(#1)*
- **mywebmethodsserver, developerportal: ingress rendered invalid YAML** (`---apiVersion`). Whitespace trimming in the apiVersion selection merged the document separator into the next line. Verified on Kubernetes 1.29 (`networking.k8s.io/v1`) and 1.17 (`v1beta1`). *(#1)*
- **universalmessaging: `appVersion` was parsed as a number.** Now `"10.15"`. *(#1)*

## New: secure BPM / Process Engine deployment

| Example | Purpose |
|---------|---------|
| [`microservicesruntime/examples/process-engine-secure`](../../microservicesruntime/examples/process-engine-secure/) | Process Engine with all JDBC and MWS passwords taken from a Kubernetes Secret via `$secret{}`, non-root security context, and a documented password-rotation procedure |
| [`microservicesruntime/examples/process-engine-stateful-secure`](../../microservicesruntime/examples/process-engine-stateful-secure/) | The same as a StatefulSet for multi-replica deployments (stable pod names, per-pod storage, ordered startup) |
| [`examples/secure-bpm`](../../examples/secure-bpm/) | End-to-end order for a secure stack: UM, then MWS with an external Secret, then the Process Engine |
| [`examples/restricted-openshift`](../../examples/restricted-openshift/) | Values for restricted / OpenShift SCC: non-root UID 1724, `fsGroup`, all capabilities dropped, `RuntimeDefault` seccomp, no root init containers |

In both secure Process Engine examples, the UM topic-creation Job now runs on both `post-install` and `post-upgrade`. Topics such as `PERestartTopic` are re-created if they are missing after a `helm upgrade`, and an already existing topic no longer fails the Job. The original `process-engine` example is unchanged. *(e8b6dac)*

## CI/CD

- All workflows moved from a self-hosted runner, which the fork does not have, to GitHub-hosted `ubuntu-latest`. *(#2)*
- The **Lint and test all Charts** workflow runs on every push and pull request. It runs `helm lint` and `helm template` on every chart (charts are discovered automatically), tests ingress on and off for MWS and Developer Portal, and renders all Process Engine examples and the OpenShift values.
- **Release Charts** publishes to `xudaniel.github.io/webmethods-helm-charts/charts`. It no longer publishes under `ibm.github.io` and no longer force-pushes `gh-pages`.
- The README regeneration workflow commits only when something changed and never force-pushes.

## Documentation

- The README now installs from this fork's Helm repository and lists the published chart versions. Chart and utility links open this fork's documentation. *(#3)*
- New [security & reliability roadmap](../security-reliability-roadmap.md) and [release specification](../RELEASING.md).

## How to install

```shell
helm repo add webmethods-xu https://xudaniel.github.io/webmethods-helm-charts/charts
helm repo update
helm search repo webmethods-xu
```

## Upgrade notes

- **No breaking changes** for anyone already using this fork's charts.
- **Do not upgrade from upstream chart versions that are newer than this release.** Upstream has since published MWS 1.4.0, Developer Portal 1.1.0, UM 1.5.0, MSR 1.6.0 and API Gateway 3.16.0. Moving from those to this release would be a downgrade. Those users should wait for the next fork release, which will include an upstream sync.
- If you previously relied on MWS always reading `<release>-mws-secrets`, nothing changes as long as `mws.secretName` is unset.

## Known issues

1. **Process Engine client IDs are not yet unique per pod.** In `process-engine-stateful-secure`, `clientID` and `CLIENTPREFIX` are derived from the release name, so every replica renders the same values (for example `pe` and `pe-pe`). The README describes a per-pod pattern that the values file does not implement yet. Run a single replica, or override these values per pod, until this is fixed in the next release.
2. **The UM topic Job always reports success.** To tolerate topics that already exist, it ends with `exit 0`, so a real failure (UM unreachable, authentication error) is only visible in the Job log. Check the log after install or upgrade.
3. **The fork is 21 commits behind upstream `main`.** The missing changes include Kubernetes Gateway API / HTTPRoute support as an ingress replacement, LoadBalancer source ranges, an Elasticsearch environment setting, and replacements for dead documentation links.
4. **API Control Plane ConfigMaps still contain default plaintext passwords** (for example `APICP_STORE_ASSETS_PASSWORD`). The Secret hardening in this release covers the BPM path only.
5. **Chart dependencies still download the `common` library from `ibm.github.io`.** If upstream stops hosting it, `helm dependency update` will fail.
6. **No `values.schema.json`.** Invalid values are not caught at install time.
7. **GitHub Pages must be enabled** (Settings → Pages → `gh-pages`) before `helm repo add` with the fork URL works.

## Verification

- `helm lint`: 8 of 8 charts pass.
- `helm template`: every chart, ingress on and off, all Process Engine examples, OpenShift values.
- CI: **Lint and test all Charts** and **Release Charts** succeeded on GitHub-hosted runners for the merge commits of #2 and #3.

## Included changes

- #1 fix: make all charts pass helm lint; fix MWS NOTES.txt crash
- #2 ci: run all workflows on GitHub-hosted runners
- #3 docs: point README install and links to this fork
- #4 docs: release notes, changelog, versioning spec, PRD
- Direct commits on `main` (2026-12-05): secure Process Engine examples, StatefulSet example, MWS `secretName` fix, resilient UM topic Job, OpenShift values, secure BPM guide, roadmap
