# Secure Process Engine Deployment (MSR)

This example is a hardened version of the standard `process-engine` example.

## What changed (security & reliability)

- All passwords (JDBC pools, MWS admin, etc.) are **no longer written into ConfigMap / values**.
- Passwords are referenced via `$secret{KEY}` syntax and mounted from a Kubernetes Secret.
- Recommended `securityContext` for restricted / OpenShift environments is included.
- Client prefix / clientID still use release name for uniqueness.

## Prerequisites

1. Create the secret **before** installing the chart (do not put real passwords in values files):

```bash
kubectl create secret generic pe-secrets \
  --from-literal=JDBC_PE_PASSWORD='your-pe-db-password' \
  --from-literal=JDBC_PA_PASSWORD='your-pa-db-password' \
  --from-literal=JDBC_ARCHIVE_PASSWORD='your-archive-db-password' \
  --from-literal=JDBC_CUS_PASSWORD='your-cus-db-password' \
  --from-literal=MWS_ADMIN_PASSWORD='your-mws-admin-password'
```

2. Adjust the `secretName` in `values.yaml` if you use a different secret name.

## Install

```bash
helm install my-pe ./microservicesruntime/helm \
  -f microservicesruntime/examples/process-engine-secure/values.yaml \
  --set microservicesruntime.um.url=nsp://my-um:9000 \
  --set microservicesruntime.mws.host=my-mws
```

## Password rotation

1. Update the Secret (`kubectl edit secret pe-secrets` or recreate it).
2. Restart the pods (or use a reloader annotation if you have one).
3. The `$secret{}` references will pick up the new values on next start.

## Notes

- The UM topic Job runs on `post-install` and `post-upgrade`. It creates the Process Engine topics and then verifies them with `GetChannelInfo`; if a topic is still missing it fails the Helm hook. Set `STRICT_TOPIC_CHECK` to `"false"` in the Job env to only log the problem. Details: [process-engine-stateful-secure](../process-engine-stateful-secure/README.md#um-topic-job).
- Run this example with a single replica. For several replicas use the StatefulSet example, which gives every pod its own client IDs.
- See also the top-level `docs/security-reliability-roadmap.md` for the broader plan.
