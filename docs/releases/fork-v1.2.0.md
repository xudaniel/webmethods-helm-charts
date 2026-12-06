# fork-v1.2.0: Upgrade-Safe, Scalable Process Engine

| | |
|---|---|
| **Release** | `fork-v1.2.0` |
| **Date** | 2026-12-05 |
| **Repository** | [xudaniel/webmethods-helm-charts](https://github.com/xudaniel/webmethods-helm-charts) (fork only, not an IBM release) |
| **Upstream base** | `IBM/webmethods-helm-charts` @ `a01cfb3` (2026-12-04), unchanged since fork-v1.1.0 |
| **Helm repository** | `https://xudaniel.github.io/webmethods-helm-charts/charts` |
| **Previous release** | [fork-v1.1.0](fork-v1.1.0.md) |
| **Versioning** | See [docs/RELEASING.md](../RELEASING.md) |

## Highlights

- **Each Process Engine pod gets its own client IDs (R7).** In the StatefulSet example, `my-pe-0` and `my-pe-1` no longer share JMS / UM client IDs, so the Process Engine can run with several replicas.
- **The UM topic Job now reports real failures (R6).** The secure Process Engine examples verify that the topics exist after creating them, and fail the Helm hook if one is still missing. A topic that already exists is still fine.
- **Both behaviors are tested in CI.** A new test script renders the examples, checks the client ID wiring, and runs the topic Job script against a stubbed UM tool in five scenarios.

## Chart versions

No chart templates changed. Every change is in the examples, the tests and the CI workflow, so chart versions stay as in fork-v1.1.0: MWS 1.4.2, Developer Portal 1.1.2, UM 1.5.2, MSR 1.6.1, API Gateway 3.16.1, API Control Plane 1.2.1, API Analytics Store 1.0.1, common 2.0.0.

## Unique client IDs per pod (R7)

`microservicesruntime/examples/process-engine-stateful-secure` now:

1. Injects the pod name with the Kubernetes downward API (`POD_NAME` from `metadata.name`) and builds three IDs from it through `extraEnvs`: `PE_CLIENT_PREFIX` and `PE_JMS_CLIENT_ID` (`$(POD_NAME)`), and `PE_NONTX_CLIENT_ID` (`$(POD_NAME)-pe`).
2. Reads them in `application.properties` with MSR's `$env{...}` configuration-variable syntax:
   - `messaging.IS_UM_CONNECTION.CLIENTPREFIX=$env{PE_CLIENT_PREFIX}`
   - `jms.DEFAULT_IS_JMS_CONNECTION.clientID=$env{PE_JMS_CLIENT_ID}`
   - `jms.PE_NONTRANSACTIONAL_ALIAS.clientID=$env{PE_NONTX_CLIENT_ID}`

StatefulSet pod names are stable across restarts and include the release name, so the IDs stay the same for a given pod and never collide between releases. The chart already passed `extraEnvs` to StatefulSets, so no template change was needed. The non-StatefulSet `process-engine-secure` example is unchanged on this point and is documented as single-replica only.

## Topic Job that fails visibly (R6)

In both `process-engine-secure` and `process-engine-stateful-secure`, the `deploy-pe-assets-to-um` Job (on `post-install` and `post-upgrade`):

1. runs `CreateJMSTopic` for `PEBroadcastTopic` and `PERestartTopic`, and treats a non-zero result as "may already exist";
2. checks each topic with `GetChannelInfo`;
3. exits with an error if any topic is still missing, so `helm install` / `helm upgrade` reports the problem, and keeps the failed Job for its log.

A new Job environment variable, `STRICT_TOPIC_CHECK` (default `"true"`), can be set to `"false"` to only log the problem, which is the old behavior.

## Tests and CI

- New `tests/test_process_engine_examples.py` (28 checks). It needs only `helm`, Python with PyYAML, and bash.
- It runs in the **Lint and test all Charts** workflow on every push and pull request.
- Run against the fork-v1.1.0 examples it fails 14 checks, which shows that it detects the old shared IDs and the always-successful Job.

## Upgrade notes

- **Client IDs change on upgrade.** For an existing StatefulSet install of the example, the IDs change from the release name (for example `pe`, `pe-pe`) to per-pod names (`pe-0`, `pe-0-pe`, ...). Durable subscriptions registered under the old IDs may stay in UM. Upgrade in a maintenance window and check UM for leftover durables named after the release.
- **The topic Job can now fail an install or upgrade.** If UM is unreachable or the URL is wrong, the Helm hook fails where it used to pass silently. Fix the UM connection, or set `STRICT_TOPIC_CHECK` to `"false"` temporarily.

## Known issues

1. **Not yet verified against a running MSR and UM.** All checks are render-level and use a stubbed UM tool. Two assumptions need a live test before production use:
   - that MSR resolves `$env{...}` for these JMS and messaging keys in the target version (the configuration-variable mechanism is documented, but these exact keys were not run);
   - that `GetChannelInfo` returns a non-zero exit code when a channel does not exist.
2. **API Control Plane ConfigMaps still contain default plaintext passwords.**
3. **No `values.schema.json`** (fork-v1.3.0).

## Verification

- `tests/test_process_engine_examples.py`: 28 of 28 checks pass.
- `helm lint` and `helm template`: all 8 charts pass; all Process Engine examples, the OpenShift values and the Gateway examples render.
- CI green on #7.

## Included changes

- #7 feat: per-pod unique Process Engine client IDs; topic Job fails when topics are missing; Process Engine example tests in CI; fork-v1.2.0 release docs
