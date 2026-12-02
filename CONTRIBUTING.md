# Contributing to GuardFlow

We welcome bug reports, tests, documentation and improvements to GuardFlow’s input guards. Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Where to report a problem

For ordinary bugs, search the [issue tracker](https://github.com/SowmyaLR/GuardFlow/issues) first. Include the GuardFlow and Python versions, the guard or engine involved, a minimal synthetic input, and the expected and observed behavior. For a feature request, describe the application need and the behavior you propose.

For a suspected vulnerability, follow [the security policy](SECURITY.md). Use **Security → Advisories → Report a vulnerability** when available. If the button is missing, ask a maintainer for a private channel without disclosing the vulnerability. Keep sensitive details out of public issues and pull requests. Use synthetic data even in private reports.

## Set up a development environment

Fork the repository, clone your fork and open its root directory. Use Python 3.10 or later. On macOS or Linux, run:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev,secrets]'
python -m pytest tests/test_flow.py tests/test_input_sanitizer.py tests/test_token_limit_guard.py tests/test_secrets_guard.py tests/test_detect_secrets_engine.py
```

On Windows PowerShell, create the environment with `py -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1`. Then run the same install and test commands.

The core package declares no required runtime dependencies. The `dev` extra installs pytest, build and twine. The focused suite above exercises the real detect-secrets engine, so it also needs `secrets`. The PII, prompt-injection and latency tests import optional engine dependencies during collection.

| Runtime extra | Dependencies |
| --- | --- |
| `pii` | Presidio Analyzer and Flair |
| `injection` | Transformers and PyTorch |
| `secrets` | detect-secrets |
| `all` | All three runtime groups |

For the full suite, install `python -m pip install -e '.[dev,all]'` and run `python -m pytest -v`. To run one module while iterating, use `python -m pytest tests/test_pii_guard.py -v`. To check packaging, run `python -m build` followed by `python -m twine check dist/*` in a POSIX shell.

## Submit a pull request

Create a branch in your fork and keep each change focused. For a guard behavior change, add a test under `tests/` that checks the expected result with synthetic input. Update the README examples when the public API or installation steps change. In the pull request, explain the user-visible effect, link any related issue, and list the test commands you ran.

GuardFlow is distributed under the [Apache License, Version 2.0](LICENSE). Section 5 describes the terms for contributions intentionally submitted for inclusion. Identify third-party material and preserve its license and attribution notices so reviewers can check compatibility.
