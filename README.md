# PhysScripts

PhysScripts is a collection of Python functions for solving physics problems,
based generally on OpenStax *University Physics* volumes 1 and 2. It covers
topics including kinematics, Newton's laws, energy and momentum, rotation,
thermodynamics, electricity, magnetism, and gravitation, with unit-aware
quantities through Pint.

See the [documentation](docs/index.md) for chapter guides and examples.

## Installation

### Requirements

- Python 3.12 or newer
- `pip`

### Install from GitHub

Install the latest released package directly from GitHub with pip:

```bash
python -m pip install "https://github.com/BenjaminEwe/PhysScripts/archive/refs/tags/latest.tar.gz"
```

The `latest` tag always points at the most recent release. To install a
specific release instead, replace `latest` with that release's tag (see the
[releases page](https://github.com/BenjaminEwe/PhysScripts/releases)). pip will
also install the runtime dependencies:

- `pint` — units and quantity handling
- `sympy` — symbolic mathematics
- `numpy` — numerical calculations

### Updating to the latest version

To upgrade an existing installation to the latest release, re-run the install
command with `--upgrade` and `--no-cache-dir`:

```bash
python -m pip install --upgrade --no-cache-dir "https://github.com/BenjaminEwe/PhysScripts/archive/refs/tags/latest.tar.gz"
```

Each release carries a unique version (`<base>.post<N>`), so `--upgrade` always
detects new releases. `--no-cache-dir` is needed because the `latest` URL is
mutable: without it, pip may reuse a cached build of an older release instead
of downloading the new tarball.

### Development and documentation

To work from a source checkout, clone the repository and install the development
dependencies:

```bash
git clone https://github.com/BenjaminEwe/PhysScripts.git
cd PhysScripts
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m pytest
```

On Windows, activate the virtual environment with `.venv\Scripts\activate`
instead of the `source` command above.

The `dev` extra includes `pytest`, `pytest-xdist`, `pytest-bdd`, and
`matplotlib`.

To install the documentation dependencies and build the site:

```bash
python -m pip install -e ".[docs]"
python -m zensical build --clean --strict
```

The `docs` extra installs Zensical. Documentation source files are in `docs/`.

## AI disclosure

This entire project was vibe-coded by Mistral Vibe.

## License

PhysScripts is licensed under the [MIT License](LICENSE).
