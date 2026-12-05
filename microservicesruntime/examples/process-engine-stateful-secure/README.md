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
- clientID / CLIENTPREFIX use `{{ .Release.Name }}-{{ .Values.podNameSuffix }}` pattern (or hostname via downward API if you extend it)
- All passwords via `$secret{}`
- Restricted securityContext
- Resilient UM topic Job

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

With StatefulSet the pods are named `my-pe-0`, `my-pe-1`, etc.  
In the values we set:

```yaml
CLIENTPREFIX: "{{ .Release.Name }}"
clientID: "{{ .Release.Name }}"
```

For stricter uniqueness you can later inject the pod hostname via downward API (the chart already supports `extraEnvs`).  
Current pattern is already much safer than a pure Deployment.

## Notes

- Enable persistence if you want per-pod or shared storage for packages/logs.
- CSQ (client-side queuing) only makes sense with StatefulSet.
- See also the non-stateful secure example if you only run a single replica.
