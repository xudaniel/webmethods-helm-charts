# Release & Versioning Specification (xudaniel fork)

This document defines how releases of the fork `xudaniel/webmethods-helm-charts` are numbered, published and documented. It applies **only to this fork**. Nothing here is pushed to or published under the upstream `IBM/webmethods-helm-charts` repository.

## 1. Two independent version numbers

| What | Format | Example | Where it lives |
|------|--------|---------|----------------|
| **Fork release** (the whole repository at a point in time) | `fork-vMAJOR.MINOR.PATCH` | `fork-v1.0.0` | Git tag + GitHub Release in this fork |
| **Chart version** (one Helm chart) | SemVer `MAJOR.MINOR.PATCH` | `1.3.2` | `version:` in each `*/helm/Chart.yaml` |

The `fork-` prefix keeps fork release tags from ever colliding with tags that upstream may create later.

## 2. When to bump the fork release

| Bump | When | Examples |
|------|------|----------|
| **MAJOR** | A user must change their values, secrets or install procedure to upgrade | Renamed or removed values key; new required Secret; changed default resource names |
| **MINOR** | New capability that is backward compatible | New chart, new example, new CI gate, upstream sync that adds features |
| **PATCH** | Fixes, documentation and CI only | Template bug fix, README correction, workflow fix |

The fork release takes the highest bump of any change it contains.

## 3. When to bump a chart version

- Any change under `*/helm/templates/`, `values.yaml` defaults or `Chart.yaml` metadata **must** bump that chart's `version`.
- Follow SemVer: template bug fix → PATCH, new optional values → MINOR, breaking values change → MAJOR.
- `appVersion` is a **string** (`"10.15"`), never a number.
- Documentation-only changes (`README.md`, examples) do not require a chart bump.
- A released chart version is immutable: never republish different content under the same version.

## 4. Relationship to upstream

- Every fork release records the upstream commit it is based on (the *upstream base*).
- After syncing with upstream, each fork chart version must be **greater than or equal to** the upstream version it now contains, so that `helm upgrade` from an upstream install is never a downgrade.
- Fork releases are installed from the fork's own Helm repository, under its own repo name (`webmethods-xu`), so the two sources are never mixed by accident.

## 5. Release checklist

1. All PRs for the release are merged into `main`; the **Lint and test all Charts** workflow is green.
2. `helm lint` passes for every chart (CI enforces this).
3. Chart versions are bumped according to section 3.
4. Add the release notes as `docs/releases/fork-vX.Y.Z.md` and a new entry at the top of `CHANGELOG.md`.
5. Merge to `main`; the **Release Charts** workflow packages the charts and publishes them to `gh-pages`.
6. Create the annotated tag `fork-vX.Y.Z` on the merge commit and a GitHub Release whose body is the release notes file.
7. Verify: `helm repo update && helm search repo webmethods-xu` lists the new chart versions.
