1. Repository: https://github.com/BenjaminEwe/PhysScripts — the remote `origin` is already configured in the local clone, and the git credential store holds the PAT, so plain `git push`/`git pull` over HTTPS works.
2. Do all development on branches and then send a pull request. Pull requests will be approved by other parties — never push directly to `main`.
3. The fine-grained GitHub PAT is stored in `.secrets/github-pat.txt`, which is gitignored. Never commit it or copy its contents into any file that gets committed. If the PAT ever leaks, it must be rotated immediately.
