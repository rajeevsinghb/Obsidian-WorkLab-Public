# Obsidian WorkLab — Public Runner

Public repository for generic WorkLab automation and GitHub-hosted execution. Project source, private inputs, full test logs and acceptance evidence remain in the private workspace: https://github.com/rajeevsinghb/Obsidian-WorkLab-Private

## Why WorkLab exists

The private Obsidian vault has a limited free-account GitHub Actions allowance. WorkLab separates reusable execution from private project content so supported jobs can run from this public repository under GitHub's public-repository runner policy.

## Current workflow

**WorkLab UASDS A-H Acceptance** is manually dispatched and requires the full 40-character SHA of a commit in the private workspace. It checks out that exact commit using a fine-grained read-only token, runs the ordered UASDS A-H acceptance runner, and prints only a sanitized stage summary.

The runner pins Ubuntu 24.04 and Python 3.14.4 (the required Python build is available for Ubuntu 24.04 x64), installs the candidate's root requirements.txt when present, and pins Bandit 1.9.2 plus pip-audit 2.10.1. Legacy candidates without a requirements.txt use jsonschema 4.25.1 as a compatibility fallback. See docs/SECURITY-AND-EXECUTION.md.

## One-time private-source access

1. Create a fine-grained personal access token scoped only to Obsidian-WorkLab-Private.
2. Grant **Contents: Read-only** and no other repository permissions.
3. Add it to this repository's Actions secrets as WORKLAB_PRIVATE_READ_TOKEN.
4. The checkout step uses persist-credentials=false; the token is not retained in the checked-out repository's Git config.
5. Never use a classic PAT or a token with write permissions.

See docs/SECURITY-AND-EXECUTION.md.

## Privacy rules

- No private source or user data is committed here.
- No pull_request_target, automatic fork execution, or automatic private checkout.
- No private write-back credential is available to this public workflow.
- Detailed logs, source paths, security findings and artifacts are not published.
- Only manually dispatched workflows may access the private repository.
- Review public workflow changes before execution; the runner executes code from the pinned private commit.

## Cost caveat

GitHub's public-repository hosted-runner policy is subject to GitHub terms, availability and policy changes. The job is dispatched from this public repository because the caller repository determines Actions billing. A reusable workflow called by the private repository would not move the private caller's minutes to the public repository.
