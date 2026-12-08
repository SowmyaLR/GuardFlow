# Changelog

All notable changes to GuardFlow will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project follows [Semantic Versioning](https://semver.org/).

## [0.1.1] — 2026-12-08

### Fixed

- Resolved a dependency compatibility issue in `PIIGuard` by raising the minimum required version of `presidio-analyzer` from `2.2.0` to `2.2.364`.
- Prevented installations with older Presidio Analyzer versions that do not provide `NoOpNlpEngine`, an API required by GuardFlow's Flair-based PII detection engine.

### Validation

- Verified the minimum dependency configuration with Presidio Analyzer `2.2.364` on Python `3.10.22`.
- Verified successful import of `NoOpNlpEngine`.
- Successfully executed a synthetic email redaction smoke test using `PIIGuard`.

### Contributors

Thanks to [@surya-tn99](https://github.com/surya-tn99) for implementing and validating this fix.

### References

- [Issue #6 — Resolve Presidio minimum-version incompatibility in PIIGuard](https://github.com/SowmyaLR/GuardFlow/issues/6)
- [PR #9 — Raise the minimum Presidio Analyzer version to 2.2.364](https://github.com/SowmyaLR/GuardFlow/pull/9)

## [0.1.0] — 2026-11-15

First release on PyPI. GuardFlow provides local input checks for token limits, text sanitization, secrets, personally identifiable information and prompt injection. Optional engine dependencies can be installed separately.

[Release description and distribution files on PyPI](https://pypi.org/project/guardflow/0.1.0/)

[0.1.1]: https://github.com/SowmyaLR/GuardFlow/compare/v0.1.0...v0.1.1
[0.1.0]: https://pypi.org/project/guardflow/0.1.0/