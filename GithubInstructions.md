1. Repository: https://github.com/BenjaminEwe/PhysScripts — the remote `origin` is already configured in the local clone, and the git credential store holds the PAT, so plain `git push`/`git pull` over HTTPS works.
2. Do all development on branches and then send a pull request. Pull requests will be approved by other parties — never push directly to `main`.
3. The fine-grained GitHub PAT is stored in `.secrets/github-pat.txt`, which is gitignored. Never commit it or copy its contents into any file that gets committed. If the PAT ever leaks, it must be rotated immediately.

# CI (GitHub Actions)

Defined in `.github/workflows/`:

* `tests.yml` — runs `pytest` on every pull request, every push to `main`, and on demand, across Python 3.12–3.14. A PR should not be merged with failing tests.
* `docs.yml` — builds the Zensical site in strict mode. On pull requests that touch `docs/` or `zensical.toml` it acts as a build check; on pushes to `main` it also publishes the site to GitHub Pages (https://benjaminewe.github.io/PhysScripts/).

When opening a pull request, enable GitHub's native auto-merge so it merges
itself as soon as the required checks pass: `gh pr merge --auto --merge`.
This needs the repo setting *Settings → General → Pull Requests →
"Allow auto-merge"* to be on.

Agents: push branches and open pull requests proactively — do not ask first.
If the user asks to commit something and other good, finished work is sitting
uncommitted, commit that too. Only check before something potentially
destructive to main history (force-push, history rewrite, deleting branches).

When adding a new documentation page, remember to add it to the `nav` list in `zensical.toml`, or the strict build will fail on PRs that touch docs. The published site is deployed from Actions (Pages source: GitHub Actions), so never commit the generated `site/` directory — it is gitignored.
