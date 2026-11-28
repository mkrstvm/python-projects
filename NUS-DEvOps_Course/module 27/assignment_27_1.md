# Required Assignment 27.1
# AI-Assisted CI/CD Pipeline Design and Security Review

## Question 1 – Prompt Design and Risks

### 1.1 Detailed, Context-Rich Prompt

```text
Create a secure GitHub Actions CI/CD workflow for a containerized Node.js application.

Repository assumptions:
- The application uses npm and contains package.json and package-lock.json.
- Source code is in the repository root.
- The Dockerfile builds a production-ready image.
- The container registry is GitHub Container Registry (ghcr.io).

Workflow requirements:
- Trigger on pull requests to main and pushes to main.
- On every pull request, run npm ci, linting, tests, and a Docker build for validation.
- Do not publish images from pull requests.
- On pushes to main, run npm ci, linting, tests, a Docker build, and publish the image.
- Tag the image with the Git commit SHA and the latest tag.
- Use official setup-node, docker/login-action, docker/build-push-action, and metadata-action actions.
- Pin third-party actions to immutable commit SHAs where possible.
- Authenticate with GITHUB_TOKEN using repository and workflow permissions; do not include plaintext credentials.
- Set packages: write and contents: read; use actions/checkout, setup-node, and Docker actions safely.
- Add a concurrency setting to prevent overlapping deployments.
- Cache dependencies where practical.
- Add a small comment explaining why pull-request image publication is disabled.
- Provide a complete .github/workflows/ci-cd.yml file using current GitHub Actions syntax.
- Include a validation plan or commands for locally linting and testing the workflow before merge.
```

### 1.2 Risks of an Overly Vague Prompt

1. **Unsafe or incorrect assumptions:** The model may assume an unsuitable package manager, trigger, registry, Dockerfile location, test command, or deployment environment. This can produce a workflow that fails silently or deploys incorrectly.
2. **Missing security and authentication requirements:** A vague prompt may lead to hardcoded passwords, excessive token permissions, insecure shell-based login, mutable action tags, or publishing from untrusted pull-request contexts.

## Question 2 – Code Review and Refactoring

### 2.1 Critical Security and Operational Flaws

1. **Exposed hardcoded credentials:** `admin` and `password123` are plaintext and could be discovered in repository history, workflow logs, forks, or by anyone who can view the repository. Committing secrets makes them difficult to rotate safely.
2. **Non-standard and error-prone authentication:** The shell performs Docker login directly and lacks the access-control, masking, and maintainability features of official GitHub Actions. The workflow also incorrectly assumes the image name and tag and does not specify credential permissions, registry endpoint, provenance, or build context.

### 2.2 Recommended Refactoring

For GitHub Container Registry:

```yaml
permissions:
  contents: read
  packages: write

steps:
  - name: Check out repository
    uses: actions/checkout@v4

  - name: Log in to GitHub Container Registry
    uses: docker/login-action@v3
    with:
      registry: ghcr.io
      username: ${{ github.actor }}
      password: ${{ secrets.GITHUB_TOKEN }}

  - name: Build and push image
    uses: docker/build-push-action@v6
    with:
      context: .
      push: true
      tags: ghcr.io/${{ github.repository_owner }}/myapp:latest
```

For Docker Hub or another external registry, use repository secrets such as `DOCKER_USERNAME` and `DOCKER_PASSWORD`, or preferably a short-lived token. Do not place any credential in the workflow source.

## Question 3 – Permissions and Least Privilege

### 3.1 Why Default Permissions Are Dangerous

A workflow's `GITHUB_TOKEN` can give untrusted or compromised workflow code the ability to read or modify repository resources if permissions are too broad. Default permissions vary with repository and organization settings. If elevated write permissions are inherited, a pull-request compromise or malicious dependency/script could alter contents, create releases, modify packages, or abuse Actions resources. An explicit permissions block makes the CI/CD security boundary visible and predictable.

### 3.2 Principle of Least Privilege

- `contents: read`: Allows the workflow to check out source code and read repository metadata, but does not grant permission to create commits or modify branches.
- `packages: write`: Grants only the permission needed to publish or update container packages. It should be enabled only in the job or workflow that performs the push, preferably only for a protected `main` branch push rather than pull-request builds.

The result is a least-privilege design: CI builds receive read access to source and package publication rights only where needed. Other write scopes, such as `actions`, `deployments`, `issues`, or `contents: write`, should remain unset unless a specific job requires them.

## Question 4 – Verification Framework

Before an AI-generated workflow or IaC configuration is merged into `main`, use this three-step framework:

### Step 1 – Static Syntax and Policy Validation

Run local or CI-side validation first:

- Parse and lint the YAML with `yamllint` or `actionlint`.
- Use repository policy tooling such as Checkov or Conftest for IaC policy checks.
- Verify action versions, required permissions, secret references, forbidden credentials, Dockerfile syntax, and generated diffs.
- Run secret scanning and dependency/container scanning (for example, Trivy).

This step catches malformed YAML, deprecated syntax, dangerous permissions, embedded secrets, and obvious policy violations before execution.

### Step 2 – Isolated Dry Run and Controlled Execution

- Open a feature branch and pull request.
- Run the workflow against a disposable environment or staging registry and namespace.
- Enable no-publish behavior for pull requests; confirm tests, build context, tags, and cache behavior.
- Require at least one human review of the complete workflow diff and permissions changes.
- Test success and failure paths, including invalid credentials and failed tests.

Because pull-request workflows may run untrusted code, review expression use, shell injection risks, third-party actions, and network access carefully.

### Step 3 – Security, Operational, and Merge Gate

- Scan the built image with Trivy or an equivalent tool and fail on defined critical vulnerabilities.
- Verify that only the approved job can read/write the required secrets or packages.
- Perform a controlled merge or protected-branch release, followed by monitoring of logs and package publication.
- Require passing lint, tests, policy checks, and security scans before merge.
- Document rollback and credential revocation procedures.

Merge only after all gates pass and the workflow is evaluated by a human reviewer.
