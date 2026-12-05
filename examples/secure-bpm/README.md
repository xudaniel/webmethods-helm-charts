# Secure BPM Stack Example

Combined secure values for a typical BPM deployment:

- Microservices Runtime as Process Engine (using the secure example)
- My webMethods Server (with external secret)
- Universal Messaging (assumed already present or deployed separately)

## Recommended order

1. Deploy / have UM ready.
2. Create secrets for PE and MWS.
3. Deploy MWS with `mws.secretName` pointing to your secret.
4. Deploy MSR (Process Engine) using `microservicesruntime/examples/process-engine-secure/values.yaml`.

## Example MWS values snippet (secure)

```yaml
mws:
  secretName: mws-db-secret   # pre-created secret with keys 'user' and 'password'
  jdbc:
    dbURL: "jdbc:wm:postgresql://mws-db:5432;databaseName=wmdb"
    type: postgresql
    # do not set user/password here if using external secret
```

Create the secret first:

```bash
kubectl create secret generic mws-db-secret \
  --from-literal=user=mwsuser \
  --from-literal=password='your-db-password'
```

## Process Engine

Use the dedicated secure example:

```bash
helm install my-pe ./microservicesruntime/helm \
  -f microservicesruntime/examples/process-engine-secure/values.yaml \
  --set microservicesruntime.um.url=nsp://my-um:9000 \
  --set microservicesruntime.mws.host=my-mws
```

## Restricted / OpenShift

Both charts now support non-root securityContext. See the process-engine-secure values for a concrete example.

See also `docs/security-reliability-roadmap.md`.
