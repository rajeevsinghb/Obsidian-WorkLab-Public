# Security and Execution Boundary

## Trust boundary

The public repository contains workflow code only. It checks out rajeevsinghb/Obsidian-WorkLab-Private at a full commit SHA using a fine-grained token scoped to this one repository with Contents: Read-only. The workflow is manually dispatched; it is not triggered by pushes, pull requests or forks.

## Required secret

Actions secret name: WORKLAB_PRIVATE_READ_TOKEN.

The token must be fine-grained, scoped only to Obsidian-WorkLab-Private, and grant Contents: Read-only. No write permission, organization-wide scope or unrelated repository access is needed. The checkout step sets persist-credentials=false so the token is not retained in the repository Git configuration.

## Execution environment

- The runner OS is pinned to Ubuntu 24.04 because the setup-python manifest provides the required Python 3.14.4 x64 build for Ubuntu 24.04; the previous ubuntu-latest run resolved to Ubuntu 26.04, where that exact build was unavailable.
- Python is pinned to 3.14.4 to match the accepted candidate's recorded runtime.
- The isolated environment's bootstrap installer is pinned to pip 26.3.1 before dependency installation and auditing. This prevents the runner image's older bundled pip from causing the candidate's pip-audit stage to fail on vulnerabilities in the installer itself.
- If the exact private candidate contains a root requirements.txt, the runner installs that pinned runtime dependency set.
- Legacy candidates without requirements.txt use the documented jsonschema==4.25.1 fallback.
- Acceptance tooling is pinned to Bandit 1.9.2 and pip-audit 2.10.1.
- Each run uses an isolated virtual environment on the public GitHub-hosted runner.

## Public output policy

The A-H runner captures detailed output in ephemeral runner storage. The workflow does not upload it as an artifact. The summary contains only candidate SHA and stage statuses. No raw command output, security findings, private source paths or private artifacts should be printed.

## Operator steps

1. Create a fine-grained token with access to only Obsidian-WorkLab-Private and Contents: Read-only.
2. Add it to this repository's Actions secrets as WORKLAB_PRIVATE_READ_TOKEN.
3. Commit and review the private candidate.
4. Copy its full SHA.
5. Open Actions -> WorkLab UASDS A-H Acceptance -> Run workflow.
6. Enter the exact SHA and start the run.
7. Save the sanitized result reference in the private workspace. If detailed diagnostics are needed, reproduce them in a private environment.

## Explicit limitations

- Stage I independent fresh-session acceptance and Stage J final review/user approval are not automated.
- Public logs are visible to anyone; workflow output must remain sanitized.
- A successful A-H run is not formal acceptance, security certification or production authorization.
