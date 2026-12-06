#!/usr/bin/env python3
"""Render-level tests for the secure Process Engine examples (fork-v1.2.0).

R7: every StatefulSet pod gets its own JMS / UM client IDs.
R6: the UM topic Job fails when a topic is still missing after creation.

Needs: helm, python3 with PyYAML, bash. Run from the repository root:
    python3 tests/test_process_engine_examples.py
"""
import os
import stat
import subprocess
import sys
import tempfile

import yaml

CHART = "microservicesruntime/helm"
STATEFUL = "microservicesruntime/examples/process-engine-stateful-secure/values.yaml"
SECURE = "microservicesruntime/examples/process-engine-secure/values.yaml"

failures = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)


def render(values):
    out = subprocess.run(
        ["helm", "template", "pe", CHART, "-f", values],
        check=True, capture_output=True, text=True,
    ).stdout
    return [d for d in yaml.safe_load_all(out) if d]


def by_kind(docs, kind):
    return [d for d in docs if d.get("kind") == kind]


def properties(docs):
    for cm in by_kind(docs, "ConfigMap"):
        for value in (cm.get("data") or {}).values():
            if "clientID" in value or "CLIENTPREFIX" in value:
                return value
    return ""


# --- R7: per-pod identity in the StatefulSet example -----------------------
docs = render(STATEFUL)
sts = by_kind(docs, "StatefulSet")
check(len(sts) == 1, "stateful example renders one StatefulSet")
env = sts[0]["spec"]["template"]["spec"]["containers"][0].get("env", []) if sts else []
names = [e["name"] for e in env]
pod = next((e for e in env if e["name"] == "POD_NAME"), {})
check(
    pod.get("valueFrom", {}).get("fieldRef", {}).get("fieldPath") == "metadata.name",
    "POD_NAME comes from the downward API (metadata.name)",
)
expected = {
    "PE_CLIENT_PREFIX": "$(POD_NAME)",
    "PE_JMS_CLIENT_ID": "$(POD_NAME)",
    "PE_NONTX_CLIENT_ID": "$(POD_NAME)-pe",
}
for name, value in expected.items():
    e = next((x for x in env if x["name"] == name), {})
    check(e.get("value") == value, f"{name} = {value}")
    if name in names and "POD_NAME" in names:
        check(names.index("POD_NAME") < names.index(name),
              f"POD_NAME is defined before {name} (needed for $(POD_NAME) expansion)")

props = properties(docs)
for line in [
    "messaging.IS_UM_CONNECTION.CLIENTPREFIX=$env{PE_CLIENT_PREFIX}",
    "jms.DEFAULT_IS_JMS_CONNECTION.clientID=$env{PE_JMS_CLIENT_ID}",
    "jms.PE_NONTRANSACTIONAL_ALIAS.clientID=$env{PE_NONTX_CLIENT_ID}",
]:
    check(line in props, f"application.properties has {line}")
check("clientID=pe\n" not in props and "clientID=pe-pe" not in props,
      "no shared release-name client IDs left in application.properties")


# --- R6: the topic Job fails when topics are missing ------------------------
STUB = """#!/bin/bash
case "$1" in
  CreateJMSTopic) [ "$MODE" = fresh ] && exit 0; exit 1 ;;
  GetChannelInfo)
    case "$MODE" in
      exists|fresh) exit 0 ;;
      down) exit 1 ;;
      partial) [[ "$*" == *PERestartTopic* ]] && exit 1; exit 0 ;;
    esac ;;
esac
"""

with tempfile.TemporaryDirectory() as tmp:
    stub = os.path.join(tmp, "runUMTool.sh")
    with open(stub, "w") as f:
        f.write(STUB)
    os.chmod(stub, os.stat(stub).st_mode | stat.S_IEXEC)

    for label, values in [("stateful-secure", STATEFUL), ("secure", SECURE)]:
        jobs = by_kind(render(values), "Job")
        check(len(jobs) == 1, f"{label}: one topic Job is rendered")
        if not jobs:
            continue
        c = jobs[0]["spec"]["template"]["spec"]["containers"][0]
        script = c["args"][-1]
        job_env = {e["name"]: e.get("value") for e in c.get("env", [])}
        check(job_env.get("STRICT_TOPIC_CHECK") == "true", f"{label}: STRICT_TOPIC_CHECK defaults to true")
        hooks = jobs[0]["metadata"].get("annotations", {}).get("helm.sh/hook", "")
        check("post-upgrade" in hooks, f"{label}: Job also runs on post-upgrade")

        cases = [
            ("fresh", "true", 0), ("exists", "true", 0),
            ("down", "true", 1), ("partial", "true", 1),
            ("down", "false", 0),
        ]
        for mode, strict, want in cases:
            run_env = dict(os.environ, PATH=f"{tmp}:{os.environ['PATH']}",
                           MODE=mode, STRICT_TOPIC_CHECK=strict, UM_URL="nsp://um:9000")
            rc = subprocess.run(["bash", "-c", script], env=run_env,
                                capture_output=True, text=True).returncode
            check(rc == want, f"{label}: UM {mode}, strict={strict} -> exit {want} (got {rc})")

print()
if failures:
    print(f"{len(failures)} check(s) failed")
    sys.exit(1)
print("All Process Engine example checks passed")
