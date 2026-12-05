# fork-v1.1.0: Upstream Sync and Self-Hosted Dependencies

| | |
|---|---|
| **Release** | `fork-v1.1.0` |
| **Date** | 2026-12-05 |
| **Repository** | [xudaniel/webmethods-helm-charts](https://github.com/xudaniel/webmethods-helm-charts) (fork only, not an IBM release) |
| **Upstream base** | `IBM/webmethods-helm-charts` @ `a01cfb3` (2026-12-04); previously `be4d183` |
| **Helm repository** | `https://xudaniel.github.io/webmethods-helm-charts/charts` |
| **Previous release** | [fork-v1.0.0](fork-v1.0.0.md) |
| **Versioning** | See [docs/RELEASING.md](../RELEASING.md) |

## Highlights

- **Caught up with IBM upstream.** All 21 upstream commits are merged. The biggest addition is Kubernetes Gateway API (Gateway and HTTPRoute) support for MSR, MWS, UM and Developer Portal, as an alternative to ingress.
- **Every chart is now at or above its upstream version**, so moving from an upstream install to this fork is never a downgrade.
- **The fork no longer depends on IBM's Helm repository.** The shared `common` library chart is downloaded from this fork's own repository, using the same pinned versions with identical content.
- **Published versions can no longer be overwritten.** The release workflow skips any chart version that is already published.

## Chart versions in this release

| Chart | Upstream | fork-v1.0.0 | fork-v1.1.0 |
|-------|----------|-------------|-------------|
| mywebmethodsserver | 1.4.0 | 1.3.2 | **1.4.2** |
| developerportal | 1.1.0 | 1.0.5 | **1.1.2** |
| universalmessaging | 1.5.0 | 1.4.5 | **1.5.2** |
| microservicesruntime | 1.6.0 | 1.5.1 | **1.6.1** |
| apigateway | 3.16.0 | 3.14.0 | **3.16.1** |
| apicontrolplane | 1.2.0 | 1.2.0 | **1.2.1** |
| apianalyticstore | 1.0.0 | 1.0.0 | **1.0.1** |
| common (library) | 2.0.0 | 2.0.0 | 2.0.0 |

Intermediate builds MWS 1.4.1, Developer Portal 1.1.1, UM 1.5.1, MSR 1.6.0 and API Gateway 3.16.0 were published when the upstream sync was merged (#5). The versions in the last column supersede them.

## From upstream (#5)

- **Kubernetes Gateway API support** in MSR, MWS, UM and Developer Portal, with new examples (`msr-gateway`, `mws-gateway`, `um-gateway`). Each example renders one Gateway and one HTTPRoute.
- **LoadBalancer source ranges** for services.
- **Developer Portal:** environment variable setting for the Elasticsearch default node set.
- **Documentation:** dead `documentation.softwareag.com` links replaced across MSR, MWS, UM and API Gateway examples.
- Upstream independently fixed the same MWS `NOTES.txt` crash that fork-v1.0.0 fixed; the two fixes are identical.

## Fork changes

- **`common` from this fork's Helm repository (#6).** All seven charts now download their pinned `common` version (1.0.3, 1.0.4 or 2.0.0, unchanged) from `xudaniel.github.io` instead of `ibm.github.io`. The 1.0.3 and 1.0.4 packages are byte-identical to IBM's. The 2.0.0 package has identical contents; only the archive timestamps differ (see below). Every chart that depends on `common` gets a patch bump because its `Chart.yaml` changed.
- **Immutable releases (#6).** The Release Charts workflow now skips any `name-version.tgz` that already exists on `gh-pages`. Before this release it repackaged and overwrote every chart on each merge to `main`. This is how `common` 2.0.0 ended up with a different archive digest from IBM's copy, although its files are the same.
- **Fork fixes from fork-v1.0.0 are all kept:** the ingress YAML fix, MWS `mws.secretName`, UM `appVersion` as a string, and the secure Process Engine and OpenShift examples.

## How to install or upgrade

```shell
helm repo add webmethods-xu https://xudaniel.github.io/webmethods-helm-charts/charts
helm repo update
helm search repo webmethods-xu
helm upgrade --install my-mws webmethods-xu/mywebmethodsserver --version 1.4.2 -f my-values.yaml
```

## Upgrade notes

- **From fork-v1.0.0:** no breaking changes. The Gateway API resources are off by default, so existing ingress setups are unchanged.
- **From upstream charts:** fork versions are now at or above upstream, so you can switch to this fork with `helm upgrade`. Pin `--version` as recommended in the README.
- **UM 1.4.5 version collision:** fork-v1.0.0 published a UM 1.4.5 that contains only the `appVersion` fix. Upstream later published a different 1.4.5 with LoadBalancer source ranges. Use **1.5.2**, which contains both changes.

## Known issues

1. **Process Engine client IDs are not yet unique per pod.** Every replica of `process-engine-stateful-secure` renders the same `clientID` and `CLIENTPREFIX`. Run a single replica until fork-v1.2.0.
2. **The UM topic Job always reports success.** Real failures are only visible in the Job log. Planned for fork-v1.2.0.
3. **API Control Plane ConfigMaps still contain default plaintext passwords.**
4. **No `values.schema.json`:** invalid values are not caught at install time.

Resolved since fork-v1.0.0: the fork is no longer behind upstream, `common` no longer comes from `ibm.github.io`, and GitHub Pages is enabled.

## Verification

- `helm lint` and `helm template`: all 8 charts pass, including ingress on and off for MWS and Developer Portal.
- All Process Engine examples and the OpenShift values render.
- Gateway examples for MSR, MWS, UM and Developer Portal each render one Gateway and one HTTPRoute.
- `helm dependency update` succeeds for all seven charts against the fork's Helm repository.
- CI (**Lint and test all Charts**) is green on #5 and #6.

## Included changes

- #5 sync: merge IBM upstream `main` @ `a01cfb3` (Gateway API, LoadBalancer source ranges, documentation fixes); chart versions at or above upstream; UM 1.4.5 collision documented
- #6 chore: `common` from the fork's Helm repository; immutable chart publishing; fork-v1.1.0 release notes, changelog, PRD plan update
