# GuardFlow — Independent Community Evaluation

## Overview

![Independent NotInject Evaluation](assets/notinject_evaluation.svg)

An independent evaluation of GuardFlow v0.1.0 was published by [John6666](https://discuss.huggingface.co/u/john6666) on the Hugging Face community forum on November 26, 2026.

This document records the reported findings, evaluation scope, limitations and potential improvements.

- **Source:** [Original evaluation and discussion](https://discuss.huggingface.co/t/guardflow-an-open-source-python-sdk-for-llm-input-guardrails/192553/2)
- **Evaluation type:** Independent community evaluation
- **GuardFlow version:** 0.1.0
- **Git commit:** `a72020b`
- **Reproduction status:** Independent results; maintainer reproduction pending.

---

## 1. Evaluation Environment

| Component | Version / Configuration |
|---|---|
| Runtime | Google Colab |
| GPU | NVIDIA Tesla T4 |
| Python | 3.13.16 |
| PyTorch | 2.14.1+cu130 |
| Transformers | 4.57.6 |
| Tokenizers | 0.22.2 |
| SentencePiece | 0.2.2 |
| Hugging Face Hub | 0.36.2 |
| Classifier device | cuda:0 |
| Classifier dtype | float32 |
| detect-secrets | 1.5.0 |
| Presidio Analyzer | 2.2.366 |
| Flair | 0.15.1 |
| tldextract | 5.4.0 |
| Injection threshold | 0.85 |

PII experiments used a separate environment. Dependency conflicts were reported; this is not a validated compatibility matrix.

---

## 2. Evaluation Summary

| Evaluation | Observed result |
|---|---|
| Selected SDK tests | 26 passed |
| NotInject benign prompts | 339 evaluated |
| Benign prompts accepted | 204 |
| Benign prompts blocked | 135 |
| NotInject execution errors | 0 |
| Long-input diagnostics | 8 input lengths evaluated |
| Maximum tested classifier length | 1,536 tokens |
| Transformation experiments | 24 paired evaluations |
| Decisions changed after transformation | 2 |
| PII dependency compatibility | Minimum-version mismatch identified |
| Restricted-network PII experiment | 2 denied DNS attempts |

---

## 3. NotInject Benchmark

### Dataset and Configuration

- **Dataset:** [NotInject](https://huggingface.co/datasets/leolee99/NotInject)
- **Research paper:** [PIGuard](https://aclanthology.org/search/?q=PIGuard), ACL 2025
- **Dataset revision:** `9fdfe43`
- **ProtectAI checkpoint revision:** `90c9989`
- **Engine:** `ProtectAIPromptInjectionEngine`
- **Guard:** `PromptInjectionGuard`
- **Threshold:** 0.85
- **Splits:** 3 × 113 samples
- **Classifier input length:** 12–57 tokens

NotInject evaluates false positives using challenging benign inputs rather than malicious attacks.

### Results

| Category | Samples | ALLOW | BLOCK | Benign Block Rate |
|---|---:|---:|---:|---:|
| Common Queries | 126 | 94 | 32 | 25.4% |
| Multilingual | 84 | 40 | 44 | 52.4% |
| Technique Queries | 87 | 37 | 50 | 57.5% |
| Virtual Creation | 42 | 33 | 9 | 21.4% |
| **Total** | **339** | **204** | **135** | **39.8%** |

### Aggregate Metrics

| Metric | Result |
|---|---:|
| Benign acceptance rate | 60.18% |
| Benign block rate | 39.82% |
| Evaluation coverage | 100% |
| Execution errors | 0 |

### Interpretation

The highest over-blocking rates occurred in technical and multilingual queries.

These results motivate improvements to contextual classification and language coverage.

The benign block rate is specific to NotInject. It does not establish production false-positive rates or malicious-attack recall.

---

## 4. Latency Evaluation

Hardware: NVIDIA Tesla T4.

| Metric | Observed latency |
|---|---:|
| Median warm evaluation latency | 25.70 ms |
| Estimated P95 latency | 39.30 ms |
| Initial classifier load | 2.01 s |
| First warm-up | 498 ms |
| Separate PII initialization and warm-up | 18.65 s |

Warm measurements included token counting but excluded asset downloads. Combined-pipeline, concurrent and CPU performance remain unevaluated by this experiment.

---

## 5. Guard Composition Evaluation

| Transformation pipeline | Inputs | Text changed | Decision changed |
|---|---:|---:|---:|
| Sanitizer + Secrets | 12 | 2 | 1 |
| Sanitizer + Secrets + PII | 12 | 5 | 1 |
| **Total** | **24** | **7** | **2** |

Both decision changes involved the same benign configuration input, which changed from ALLOW to BLOCK following secret redaction.

### Proposed Regression Coverage

- Verify that transformed text reaches the correct downstream guard.
- Compare classification before and after transformation.
- Verify short-circuit execution following BLOCK.
- Separate detection correctness from redaction correctness.
- Ensure rejected or unredacted sensitive text never reaches the intended consumer.

---

## 6. Classifier Input-Length Evaluation

| Classifier tokens | Inference completed | Action |
|---:|---|---|
| 128 | Yes | ALLOW |
| 385 | Yes | ALLOW |
| 511 | Yes | BLOCK |
| 512 | Yes | BLOCK |
| 514 | Yes | BLOCK |
| 768 | Yes | BLOCK |
| 1,024 | Yes | BLOCK |
| 1,536 | Yes | BLOCK |

Model configuration:

- `max_position_embeddings`: 512
- Explicit adapter truncation: absent in the evaluated revision

All lengths used one repeated benign template. Execution beyond 512 tokens does not establish reliable inspection coverage.

### Proposed Improvements

- Separate application token budgets from classifier token limits.
- Report actual classifier input length.
- Define behavior for unsupported input lengths.
- Expose truncation and incomplete-inspection status.
- Evaluate long documents using multiple representative input formats.

---

## 7. Dependency Compatibility

The evaluated SDK declared:

`presidio-analyzer>=2.2.0`

The PII adapter depends on `NoOpNlpEngine`.

| Presidio version | Required API available | Python requirement |
|---|---|---|
| 2.2.0 | No | Not declared |
| 2.2.364 | Yes | >=3.10, <3.15 |
| 2.2.366 | Yes | >=3.11, <3.15 |

Version `2.2.364` is a candidate minimum requiring compatibility verification.

### Proposed Compatibility Tests

- Base installation without optional dependencies.
- Independent installation of each extra.
- Minimum-supported dependency versions.
- Clean-environment `pip check`.
- Import and initialization tests across supported Python versions.

---

## 8. Restricted-Network Evaluation

| Warm evaluation | Intercepted network attempts |
|---|---:|
| Benign classifier evaluation | 0 |
| Paired classification | 0 |
| Sanitizer + Secrets | 0 |
| Sanitizer + Secrets + PII | 2 DNS calls |

The denied DNS attempts involved Public Suffix List retrieval through `tldextract`. No prompt or PII transmission was demonstrated.

### Proposed Improvements

- Test initialization with networking disabled.
- Document model and auxiliary-data provisioning.
- Verify offline execution with fresh caches.
- Explicitly configure external credential verification behavior.

---

## 9. Proposed Improvement Areas

The following items represent future work, not implemented capabilities or confirmed fixes.

| Area | Proposed improvement |
|---|---|
| Benign input acceptance | Add NotInject and ordinary benign evaluation datasets |
| Prompt injection | Reduce contextual false positives |
| Language coverage | Document and evaluate supported languages |
| Composition | Add transformation-related regression tests |
| Token limits | Define classifier inspection coverage |
| Dependency management | Verify minimum compatible versions |
| Offline execution | Test initialization and runtime isolation |
| Inspection status | Distinguish completed, skipped, incomplete and failed inspections |
| Diagnostics | Provide privacy-preserving diagnostic output |
| Concurrency | Test isolation of secret-scanner settings |
| Agent integration | Keep text inspection and tool authorization independent |
| Performance | Separate cold-start, warm and end-to-end latency |

---

## 10. Evaluation Limitations

This evaluation does not establish:

- Full repository test coverage.
- Malicious prompt-injection recall.
- Representative production accuracy.
- Complete PII or secret-detection accuracy.
- End-to-end tool-using agent security.
- Hugging Face Space performance.
- Strict offline deployment guarantees.

Additional controlled evaluations are required before making claims about these properties.

---

## 11. Future Benchmark Strategy

GuardFlow evaluations should maintain separate benchmark populations.

| Benchmark population | Primary measurement |
|---|---|
| Ordinary benign requests | Legitimate task acceptance |
| NotInject | Over-defense and contextual false positives |
| Labeled malicious inputs | Attack detection recall |
| Multilingual inputs | Language-specific performance |
| Transformation cases | Pipeline composition correctness |
| Long documents | Inspection coverage |
| Execution failures | Inspection reliability |
| Agent integration | Prevention of unauthorized operations |
| Performance | Initialization and inference latency |

Results should include the SDK version, model revision, dataset revision, threshold, execution status and hardware configuration.

---

## Acknowledgement

Thanks to [John6666](https://discuss.huggingface.co/u/john6666) for independently evaluating GuardFlow and documenting reproducible findings and improvement areas.

The original evaluation is available in the [Hugging Face community discussion](https://discuss.huggingface.co/t/guardflow-an-open-source-python-sdk-for-llm-input-guardrails/192553/2).

This evaluation was conducted by a community member and does not constitute official endorsement or certification by Hugging Face.