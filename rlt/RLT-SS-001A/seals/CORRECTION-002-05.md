# SEAL-002 correction 05 — `tools/vps_preflight.sh`

The preflight is a deliverable for the registrant's VPS; it was not a stage of this run. A test run in this workspace found two defects:

1. `df -i --output=…` is an invalid option combination.
2. `elan`, `lean` and `lake` were reported absent because `~/.elan/bin` is not on a non-login `PATH`.

**Corrections:**
- use `df -i DIR`;
- prepend `~/.elan/bin` and `~/.cargo/bin` to `PATH` inside the script's own process; report a present tool whose `--version` fails instead of printing nothing.

The script still writes nothing. The first test output is kept as `evidence/EXPLORATORY/preflight-sample-v1.txt`, and the corrected run on this workspace is `evidence/PREFLIGHT/workspace-sample.txt`. These figures describe this workspace, not the VPS.
