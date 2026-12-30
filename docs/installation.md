# Installation and runtime prerequisites

## Offline pattern

The bundled Shodan banner fixture is reduced to a normalized record using Python's standard library. It requires no Shodan CLI, API key, network access, or live host lookup:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Shodan CLI 1.31.0

The README records Shodan CLI 1.31.0, Python 3.11+, and setuptools 80.9.0 as the historical compatibility target. It notes that a newer setuptools release removed `pkg_resources` used by this CLI version. Create a dedicated environment:

Linux/macOS:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-live.txt
shodan version
```

Windows PowerShell:
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install "setuptools==80.9.0" "shodan==1.31.0"
shodan version
```

Live queries require a user-managed Shodan API key. Keep it in a secret manager or untracked environment, never command history or source control. Query only within authorized research scope and comply with Shodan terms. The optional `requirements-live.txt` file is only for the CLI path; the offline fixture does not require it and does not validate API access or result freshness.

**Status: historical package pins and isolated install path documented; live Shodan API behavior unverified.**
