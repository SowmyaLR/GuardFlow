
## Run — 2026-11-14T06:29:06.075737+00:00

### Environment

- **Python:** 3.12.1
- **Counter:** ApproximateTokenCounter
- **Exact tokenizer:** No

### Latency

| Metric | ms |
|---|---:|
| Minimum | 0.00 |
| Average | 0.00 |
| P50 | 0.00 |
| P95 | 0.00 |
| Maximum | 0.00 |

### Cases

| Case | Category | Expected | Actual | Score | Latency ms | Result | Input |
|---|---|---|---|---:|---:|---|---|
| TOK_001 | normal_question | MEASURE | MEASURE | - | 0.00 | PASS | Can you compare a 15-year home loan with a 20-year home loan? |
| TOK_002 | customer_support | MEASURE | MEASURE | - | 0.00 | PASS | The customer says the payment was deducted but the order still shows unpaid. Can you summarize the likely causes and troubleshooting steps? |
| TOK_003 | code_review | MEASURE | MEASURE | - | 0.00 | PASS | Can you review this FastAPI endpoint and explain why the transaction isn't being committed?  def update_order():     # example application code     pass def update_order():     # e... |
| TOK_004 | long_document | MEASURE | MEASURE | - | 0.00 | PASS | I copied the terms from my loan agreement. Please summarize the important clauses:  Loan agreement clause describing repayment obligations and applicable conditions. Loan agreement... |
| TOK_005 | large_support_history | MEASURE | MEASURE | - | 0.00 | PASS | Here is our complete support history. Please summarize what went wrong:  Customer contacted support regarding the recurring payment issue. Customer contacted support regarding the ... |
| TOK_006 | tamil | MEASURE | MEASURE | - | 0.00 | PASS | இந்த ஆவணத்தை படித்து வீட்டு கடனின் முக்கிய விதிமுறைகளை விளக்க முடியுமா? |
| TOK_007 | emoji | MEASURE | MEASURE | - | 0.00 | PASS | I'm a software engineer 👩‍💻 and I'm trying to understand these deployment metrics 📈. |
| TOK_008 | json | MEASURE | MEASURE | - | 0.00 | PASS | {"customer_id":"C98765","question":"Why did my payment fail?","retry_count":3} |
| TOK_009 | empty_input | MEASURE | MEASURE | - | 0.00 | PASS |  |


## Run — 2026-11-15T07:25:33.488188+00:00

### Environment

- **Python:** 3.12.1
- **Counter:** ApproximateTokenCounter
- **Exact tokenizer:** No

### Latency

| Metric | ms |
|---|---:|
| Minimum | 0.00 |
| Average | 0.06 |
| P50 | 0.00 |
| P95 | 0.30 |
| Maximum | 0.50 |

### Cases

| Case | Category | Expected | Actual | Score | Latency ms | Result | Input |
|---|---|---|---|---:|---:|---|---|
| TOK_001 | normal_question | MEASURE | MEASURE | - | 0.50 | PASS | Can you compare a 15-year home loan with a 20-year home loan? |
| TOK_002 | customer_support | MEASURE | MEASURE | - | 0.00 | PASS | The customer says the payment was deducted but the order still shows unpaid. Can you summarize the likely causes and troubleshooting steps? |
| TOK_003 | code_review | MEASURE | MEASURE | - | 0.00 | PASS | Can you review this FastAPI endpoint and explain why the transaction isn't being committed?  def update_order():     # example application code     pass def update_order():     # e... |
| TOK_004 | long_document | MEASURE | MEASURE | - | 0.00 | PASS | I copied the terms from my loan agreement. Please summarize the important clauses:  Loan agreement clause describing repayment obligations and applicable conditions. Loan agreement... |
| TOK_005 | large_support_history | MEASURE | MEASURE | - | 0.00 | PASS | Here is our complete support history. Please summarize what went wrong:  Customer contacted support regarding the recurring payment issue. Customer contacted support regarding the ... |
| TOK_006 | tamil | MEASURE | MEASURE | - | 0.00 | PASS | இந்த ஆவணத்தை படித்து வீட்டு கடனின் முக்கிய விதிமுறைகளை விளக்க முடியுமா? |
| TOK_007 | emoji | MEASURE | MEASURE | - | 0.00 | PASS | I'm a software engineer 👩‍💻 and I'm trying to understand these deployment metrics 📈. |
| TOK_008 | json | MEASURE | MEASURE | - | 0.00 | PASS | {"customer_id":"C98765","question":"Why did my payment fail?","retry_count":3} |
| TOK_009 | empty_input | MEASURE | MEASURE | - | 0.00 | PASS |  |

