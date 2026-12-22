# Security and Execution Boundary

## Trust boundary

The public repository contains workflow code only. It checks out rajeevsinghb/Obsidian-WorkLab-Private at a full commit SHA using a repository-scoped read-only deploy key. The workflow is manually dispatched; it is not triggered by pushes, pull requests or forks.

## Required secret

Actions secret name: WORKLAB_PRIVATE_READ_KEY.

The matching public key must be installed as a **read-only deploy key** on the private workspace. Do not grant write access. Do not use a personal access token. Do not store either key in the repository.

## Public output policy

The A-H runner captures detailed output in ephemeral runner storage. The workflow does not upload it as an artifact. The summary contains only candidate SHA, stage statuses and aggregate test count. No raw command output, security findings, private source paths or private artifacts should be printed.

## Operator steps

1. Commit and review the private candidate.
2. Copy its full SHA.
3. Confirm the WORKLAB_PRIVATE_READ_KEY secret is configured.
4. Open Actions -> WorkLab UASDS A-H Acceptance -> Run workflow.
5. Enter the exact SHA and start the run.
6. Save the sanitized result reference in the private workspace. If detailed diagnostics are needed, reproduce them in a private environment.

## Explicit limitations

- Stage I independent fresh-session acceptance and Stage J final review/user approval are not automated.
- Public logs are visible to anyone; workflow output must remain sanitized.
- A successful A-H run is not formal acceptance, security certification or production authorization.
