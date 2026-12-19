# AgentNotes

Notes for future agent runs: limitations, workarounds, and useful environment facts. Add to this freely.

## Environment facts (updated 2026-12-18)

* Remote: https://github.com/BenjaminEwe/PhysScripts — remote `origin` is configured and the PAT (in `.secrets/github-pat.txt`, gitignored) is also in git's credential store, so plain `git push`/`git pull` over HTTPS works.
* The remote repo uses the **SHA-256 object format**. The local clone was initialized with `--object-format=sha256`. If you ever re-clone, use `git clone --object-format=sha256 https://github.com/BenjaminEwe/PhysScripts.git`, otherwise fetch fails with "mismatched algorithms".
* `gh` (2.46.0), `curl`, `jq` are installed. `gh` can be used for PR/issue handling; authenticate with `GH_TOKEN=$(cat .secrets/github-pat.txt)` or `gh auth login` if needed.
* Git identity is set locally (user `BenjaminEwe`, noreply email).
* **Commit signing:** commits and tags in this clone are signed with the SSH key at `~/.ssh/physscripts_signing` (repo-local config: `gpg.format=ssh`, `user.signingkey`, `commit.gpgsign=true`). The public key is registered as a *Signing Key* on the GitHub account. If the key file is ever deleted, signatures break — regenerate it and re-add to GitHub. Local `git log --show-signature` needs an `allowedSignersFile` to verify; verification on GitHub works regardless.
* **Sudo:** passwordless sudo is enabled for this user (`/etc/sudoers.d/agent`: `NOPASSWD: ALL`), so `sudo <cmd>` works directly from agent shells — no terminal/password prompt needed.
* **Python environment (working since 2026-12-18):** `python3-venv`, `python3-pip` and `python3-dev` are installed (the earlier sudo gap is resolved). The project venv is at `.venv` (gitignored) with the package editable-installed (`pip install -e .`). Run tests with `.venv/bin/python -m pytest`. Installed: pint, sympy, numpy, pytest, pytest-bdd, matplotlib, zensical.
* **Revolution units:** the project's Pint registry does not define `rev`; use `rpm`, `revolution/second`, or `revolution/minute`, not `rev/s` or `rev/min`.
* `pdftotext` (poppler-utils) works, but fails with GLIBCXX errors when run from the Vibe app shell; prefix with `env -u LD_LIBRARY_PATH` (e.g. `env -u LD_LIBRARY_PATH pdftotext in.pdf out.txt`). Exam PDFs are mostly vector figures: pdftotext recovers question text but not figures.

## CI facts (updated 2026-12-18)

* GitHub Actions run on every PR and push to `main`: `tests.yml` (pytest, Python 3.12–3.14) and `docs.yml` (strict Zensical build; deploys to Pages on `main`). See `GithubInstructions.md`.
* The **SHA-256 object format** of this repo breaks `actions/checkout` on runners with "couldn't find remote ref" — the workflows set `GIT_DEFAULT_HASH=sha256` to work around it (actions/checkout#1843). Any new workflow using `actions/checkout` must set this too.
* The `main` branch is protected by the `mainProtect` ruleset: PRs required (0 approvals, so self-merge works), the four CI checks must pass, branches must be up to date, and merge conversation threads must be resolved.
* Enable native auto-merge when opening PRs: `gh pr merge --auto --merge` (repo setting "Allow auto-merge" is on).

## Agent workflow habits (added 2026-12-18)

* **Committing good work:** if the user asks to commit something and there is other good, finished work in the working tree that has not been committed yet, commit it all in the same go — do not ask first. (Leave obvious junk and accidental files, like stray scratch files, out of it and mention them instead.)
* **Pull requests:** push branches and open PRs proactively without asking. Only check with the user before doing something potentially destructive to main history, e.g. force-pushing, rewriting, or deleting shared history. Never push directly to `main` (see `GithubInstructions.md`).

## Documentation style (added 2026-12-18)

Follow `ZensicalGuidelines.md` — it now has a "Documentation style rules"
section that every docs page must obey. Two hard rules added there: formulas
are written as MathJax (`$...$` inline, `$$ ... $$` display, via the enabled
`pymdownx.arithmatex`), never as pseudo-latex/ASCII inside code blocks or
indented text; and every command documented under `## Available Commands`
must have a runnable ```python example whose commented output was verified by
actually running it — anything without one should be removed from the docs
(docs cover user-facing features only). Examples name their arguments with
explicit keyword assignments in the default parameter order
(`foo(bar=x, baz=y)`); single self-evident arguments may stay positional.
Commands are grouped under
concept-level `## <Concept>` sections (never one long "Available Commands"
list); the page template in `ZensicalGuidelines.md` shows the layout.

## Git history rewrite (2026-12-18)

The ~150 MB of binary source material (exam PDFs, OpenStax volumes, formula booklet, `ProblemSets/`) was removed from **all** history with `git-filter-repo` and force-pushed. Consequences:

* Every commit SHA changed. Old clones are invalid — re-clone, or `git fetch && git reset --hard origin/main` after deleting stale local branches.
* `InputProblems/` binaries still exist on disk locally (gitignored). The exam sets live only on disk now — back them up outside git if they matter.
* Full pre-rewrite mirror: `~/Projects/PhysScripts-pre-rewrite-backup.git` (143 MB). The pushed rewritten state: `~/Projects/PhysScripts-rewritten.git`.
* All rewritten commits were re-signed with the repo SSH key (`gpgsig-sha256` header — SHA-256 repos use that header name, not `gpgsig`). Verify with `git -c gpg.ssh.allowedSignersFile=<file> verify-commit <sha>`.
* One now-empty commit ("Add input problem sets and reference material") was pruned by filter-repo; its text changes remain via the other commit of that PR.
* **git-filter-repo 2.47.0 crashes on SHA-256 repos** (`_IDS.translate` hardcodes 40-char ids). The installed copy in `.venv/lib/python3.14/site-packages/git_filter_repo.py` is patched (`len(idnum) not in (40, 64)`; original saved as `git_filter_repo.py.sha256bak`). Re-apply the patch if the venv is rebuilt, or upgrade when upstream supports SHA-256.
