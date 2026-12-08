# Project Plan: Self-Hosted CI/CD and Release Management Platform

## Purpose

Build a self-hosted tool that helps a developer deploy and recover their own containerized application on a Linux machine. The project will automate release checks, deployment, health verification, and rollback. It is intended to be useful for personal or small-team projects without requiring a paid cloud server.

## Working title

**Design and Implementation of a Self-Hosted CI/CD and Release Management Platform with Security Gates and Automated Rollback**

## Intended user and use case

A developer has a trusted application repository and a Linux machine on which that application should run. A code change triggers an automated workflow. The workflow tests the change, builds and scans an immutable container image, and deploys a candidate release. The previous healthy release remains available until the candidate passes its checks. If verification fails, the system restores or keeps the previous release and records what happened.

## Minimum usable product (MVP)

1. **Project configuration:** a version-controlled manifest identifies the trusted application repository, image name, health endpoint, and deployment settings.
2. **CI workflow:** GitHub Actions runs application tests, builds an image tagged by commit, scans the image, and produces an SBOM artifact.
3. **Local release agent:** a controlled Linux machine receives the approved release and runs the deployment workflow using Docker Compose.
4. **Blue-green deployment:** the candidate starts beside the current release; a reverse proxy routes traffic only after health and smoke checks pass.
5. **Automatic rollback:** a failed candidate or failed post-switch verification returns traffic to the last healthy release.
6. **Release history:** the system records commit, image tag, deployment status, check results, and rollback timing.
7. **Operator interface:** a small local dashboard displays application status, recent releases, and deployment logs.

## Architecture (initial proposal)

```text
Trusted Git repository
        |
        v
GitHub Actions: tests -> image build -> vulnerability scan -> SBOM
        |
        v
Local release agent / deployment host
        |
        +--> Candidate container (blue or green)
        |         |
        |         +--> health and smoke checks
        |
        +--> Nginx switches traffic after successful checks
        |         |
        |         +--> failure: route back to last healthy release
        |
        +--> SQLite release history + local dashboard/logs
```

The first version will support one trusted application repository and one Linux deployment host. Supporting arbitrary public repositories, multi-user tenancy, Kubernetes, and public SaaS hosting is outside the initial scope.

## Functional requirements

- Run tests before a release can be deployed.
- Build an immutable container image tied to a source commit.
- Apply a documented vulnerability policy and retain scan output.
- Generate and retain an SBOM for each release candidate.
- Start the candidate without immediately removing the active release.
- Check readiness and expected application behavior before switching traffic.
- Keep or restore the previous healthy release when checks fail.
- Store a searchable local deployment history and relevant logs.
- Allow an operator to request rollback to a selected previous healthy version.

## Non-functional requirements

- Work on a personal Ubuntu/Linux host with Docker Engine and Compose.
- Require no paid cloud service for local use.
- Keep deployment secrets out of Git and out of application logs.
- Limit the first version to trusted repositories and an operator-controlled host.
- Make release outcomes understandable and reproducible.

## Evaluation plan

Compare a manual baseline with the automated workflow across successful deployments and controlled failures. Measure:

- time from release request to healthy active release;
- rollback recovery time after a health-check failure;
- duration of failed health probes during deployment;
- whether tests and security gates block configured failure cases;
- whether every deployed image can be traced to a source commit and SBOM.

Run multiple repetitions and report the observed data. Do not claim production deployment or performance results until they have actually been measured.

## Implementation phases

1. Confirm host prerequisites and create a clean project environment.
2. Build the release manager's application and local data model.
3. Define the managed application's container and health checks.
4. Implement CI tests, image build, scanning, and SBOM generation.
5. Implement blue-green deployment, traffic switching, and rollback.
6. Add release history and local dashboard.
7. Exercise successful and failed releases; collect measurements.
8. Update the dissertation outline and write the results from actual runs.

## Security boundaries

- Use a private repository for any self-hosted GitHub runner.
- Only trusted workflow changes may deploy to the local host.
- The deployment host and Docker socket are powerful; do not expose the control interface to the public internet.
- Use synthetic or non-sensitive data in the academic prototype.
- Store tokens and deployment credentials only in approved secret storage; never commit them.

## Initial stack proposal

- Python with Flask for the local operator interface/API.
- SQLite for release metadata and history.
- Docker Engine and Docker Compose for containers and local services.
- GitHub Actions for CI workflow orchestration.
- Nginx for blue-green traffic routing.
- Trivy for image vulnerability scanning; BuildKit SBOM/provenance support where available.

The stack can be adjusted if a required component is unavailable on the student's host.
