# Environment and workarounds

## Local setup

- SHA-256 repo: re-clone with
  `git clone --object-format=sha256 https://github.com/BenjaminEwe/PhysScripts.git`.
- `gh`, `curl`, and `jq` are installed. Authenticate with
  `GH_TOKEN=$(cat .secrets/github-pat.txt)` or `gh auth login`.
- Git identity and SSH commit signing are configured locally
  (`~/.ssh/physscripts_signing`); regenerate and re-register the key if lost.
- Passwordless sudo is enabled (`/etc/sudoers.d/agent`).
- Use `.venv` (editable install). Run tests with `.venv/bin/python -m pytest`;
  installed: pint, sympy, numpy, pytest, pytest-bdd, matplotlib, and zensical.
- Pint has no `rev`; use `rpm`, `revolution/second`, or `revolution/minute`.
- For `pdftotext` in the Vibe shell, use
  `env -u LD_LIBRARY_PATH pdftotext in.pdf out.txt`; PDF figures are often not
  extractable.

## History rewrite (2026-12-18)

- Binary source material was removed from all history; old SHAs/clones are
  invalid. Re-clone or reset after removing stale branches.
- Backups: `~/Projects/PhysScripts-pre-rewrite-backup.git` and
  `~/Projects/PhysScripts-rewritten.git`; local `InputProblems/` binaries are
  gitignored.
- Rewritten commits use `gpgsig-sha256`; verify with
  `git -c gpg.ssh.allowedSignersFile=<file> verify-commit <sha>`.
- `git-filter-repo` 2.47.0 crashes on SHA-256 repos. The venv copy is patched for
  64-character IDs; reapply the patch after rebuilding or upgrade upstream.
