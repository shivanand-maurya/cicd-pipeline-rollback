# Automated CI/CD Pipeline with Security Gates and Runtime Rollback

This M.Tech project demonstrates an end-to-end, self-hosted release pipeline for a small Flask application. It checks source code before image build (Gitleaks and Semgrep), runs unit and OPA policy tests, builds a Docker image, scans it with Trivy, generates an SPDX SBOM, and blocks images that fail policy. A local release manager records releases. Blue-green deployment switches Nginx traffic only after the candidate is healthy; Prometheus watches post-switch error rate and p95 latency and the controller restores the prior color after sustained degradation.

## Run locally

Requirements: Git, Python 3, Docker Engine and Docker Compose plugin. Docker commands may need `sudo` on Linux.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
bash scripts/verify.sh
python3 scripts/deploy_release.py --image "$(python3 -c 'import json; print(json.load(open("artifacts/verification.json"))["image"])')" --commit "$(git rev-parse HEAD)" --window 60
```

The first verify run downloads scanner and base images. The local dashboard is at `http://127.0.0.1:8000`; the application is at `http://127.0.0.1:8081`; Prometheus is at `http://127.0.0.1:9090`. Keep these bound to localhost.

For a rollback demonstration, stop the currently active release, run verification for a new commit/image, then set `CANDIDATE_TEST_MODE=errors` before running the deploy command. The candidate returns HTTP 503 on its main route; after traffic switches and the monitor records sustained failures, the controller switches back to the previous color. Use a fresh commit so the verification evidence matches. `CANDIDATE_TEST_MODE` is for the lab demonstration only.

## Pipeline details and examiner guide

See [PROJECT_GUIDE_HI.md](PROJECT_GUIDE_HI.md) for setup, architecture, commands, component explanations, demo scenarios, and limitations. The project plan is in [PROJECT_PLAN.md](PROJECT_PLAN.md).

GitHub Actions runs verification on hosted Ubuntu runners. The deployment job on `main` requires a private self-hosted runner on the Ubuntu Docker host; configure that runner in the repository before expecting automatic deployment. Pull requests never run on that self-hosted deployment runner.
