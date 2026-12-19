# Git, CI, and pushing

## Workflow

- Work on a branch and open a PR; never push directly to `main`. Commit chapter
  tests, implementation, and docs together in one PR.
- Push chapter branches and open PRs proactively; ask before force-pushes,
  history rewrites, or deleting shared branches.
- If asked to commit, include other finished work; exclude junk/scratch files and
  mention them.
- `origin` and HTTPS credentials are configured. `.secrets/github-pat.txt` is
  gitignored: never commit or copy the PAT; rotate it immediately if leaked.

## CI

`.github/workflows/ci.yml` runs:

- `test`: pytest on PRs and pushes to `main`, Python 3.12–3.14.
- `docs`: strict Zensical build; deploys Pages on `main`.
- `release`: on PRs after test/docs; builds the package, retests the merge commit,
  and publishes a release.

Required checks must pass. SHA-256 repos need `GIT_DEFAULT_HASH=sha256` for
`actions/checkout`.
