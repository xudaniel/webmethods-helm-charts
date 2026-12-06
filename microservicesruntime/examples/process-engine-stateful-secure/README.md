# Process Engine – StatefulSet + Secure Configuration

Recommended production pattern for Process Engine when you need **multiple replicas**.

## Why StatefulSet?

| Aspect | Deployment | StatefulSet |
|--------|------------|-------------|
| Pod name | Random | Stable (`my-pe-0`, `my-pe-1`, ...) |
| clientID / CLIENTPREFIX | Shared → conflict | Can be made unique per pod |
| Persistent storage | Shared or none | Per-pod PVC possible |
| Ordered startup | No | Yes |
| Recommended for PE | Only for single replica | **Yes for multi-replica** |

## Key settings in this example

- `statefulSet: true`
- `clientID` / `CLIENTPREFIX` are unique per pod: derived from the pod name via the downward API (see below)
- All passwords via `$secret{}`
- Restricted securityContext
- UM topic Job that runs on install and upgrade and fails if a topic is still missing (`STRICT_TOPIC_CHECK`)

## Usage

```bash
# 1. Create the secret (same as process-engine-secure)
kubectl create secret generic pe-secrets \
  --from-literal=JDBC_PE_PASSWORD='...' \
  --from-literal=JDBC_PA_PASSWORD='...' \
  --from-literal=JDBC_ARCHIVE_PASSWORD='...' \
  --from-literal=JDBC_CUS_PASSWORD='...' \
  --from-literal=MWS_ADMIN_PASSWORD='...'

# 2. Install
helm install my-pe ./microservicesruntime/helm \
  -f microservicesruntime/examples/process-engine-stateful-secure/values.yaml \
  --set microservicesruntime.um.url=nsp://my-um:9000 \
  --set microservicesruntime.mws.host=my-mws \
  --set replicaCount=2
```

## ClientID uniqueness

With a StatefulSet the pods are named `my-pe-0`, `my-pe-1`, and so on, and keep that name across restarts. The example turns the pod name into the JMS / UM client IDs in two steps.

1. Kubernetes injects the pod name and builds the IDs (`extraEnvs`):

```yaml
extraEnvs:
  - name: POD_NAME
    valueFrom:
      fieldRef:
        fieldPath: metadata.name
  - name: PE_CLIENT_PREFIX
    value: "$(POD_NAME)"
  - name: PE_JMS_CLIENT_ID
    value: "$(POD_NAME)"
  - name: PE_NONTX_CLIENT_ID
    value: "$(POD_NAME)-pe"
```

2. MSR reads them in `application.properties` with `$env{...}`:

```properties
messaging.IS_UM_CONNECTION.CLIENTPREFIX=$env{PE_CLIENT_PREFIX}
jms.DEFAULT_IS_JMS_CONNECTION.clientID=$env{PE_JMS_CLIENT_ID}
jms.PE_NONTRANSACTIONAL_ALIAS.clientID=$env{PE_NONTX_CLIENT_ID}
```

So `my-pe-0` uses `my-pe-0` / `my-pe-0-pe` and `my-pe-1` uses `my-pe-1` / `my-pe-1-pe`. Pod names include the release name, so two releases in the same namespace never share IDs.

Use this pattern only with a StatefulSet. A Deployment gives each new pod a random name, so the client IDs would change on every restart.

## UM topic Job

The `deploy-pe-assets-to-um` Job runs on `post-install` and `post-upgrade`. It creates `PEBroadcastTopic` and `PERestartTopic`, then checks each one with `GetChannelInfo`. A topic that already exists is fine. If a topic is still missing (UM unreachable, wrong URL, no permission), the Job exits with an error and `helm install` / `helm upgrade` reports it. The failed Job is kept so you can read its log.

Set the Job's `STRICT_TOPIC_CHECK` environment variable to `"false"` to only log the problem and continue.

## Notes

- Enable persistence if you want per-pod or shared storage for packages/logs.
- CSQ (client-side queuing) only makes sense with StatefulSet.
- See also the non-stateful secure example if you only run a single replica.
