
## Run — 2026-11-14T06:32:01.964116+00:00

### Environment

- **Python:** 3.12.1
- **Engine:** PresidioPIIEngine
- **NER:** Flair
- **Orchestrator:** Presidio

### Latency

| Metric | ms |
|---|---:|
| Minimum | 110.84 |
| Average | 142.11 |
| P50 | 135.78 |
| P95 | 190.07 |
| Maximum | 215.84 |

### Cases

| Case | Category | Expected | Actual | Score | Latency ms | Result | Input |
|---|---|---|---|---:|---:|---|---|
| PII_001 | customer_support | EMAIL_ADDRESS,PERSON | EMAIL_ADDRESS,PERSON,URL | - | 215.84 | FAIL | Hi, I'm Priya Raman. I placed an order last week but haven't received an update. Please reply to priya.raman@example.com. |
| PII_002 | banking_customer | PHONE_NUMBER | PHONE_NUMBER | - | 158.57 | PASS | I'm unable to complete my loan application. Please call me on +91 98765 43210. |
| PII_003 | resume_assistant | LOCATION,ORGANIZATION,PERSON | LOCATION,ORGANIZATION,PERSON | - | 145.74 | PASS | Please improve this resume line: Sanjay Kumar worked at Microsoft in Hyderabad from 2021 to 2024. |
| PII_004 | email_drafting | EMAIL_ADDRESS,PERSON | EMAIL_ADDRESS,PERSON,URL | - | 154.63 | FAIL | Write a professional follow-up email to Anjali Mehta and ask her to send the presentation to anjali.mehta@example.com. |
| PII_005 | multiple_people | PERSON | PERSON | - | 131.56 | PASS | John Smith spoke with Sarah Johnson about the project yesterday. |
| PII_006 | organization_location | LOCATION,ORGANIZATION | LOCATION,ORGANIZATION | - | 139.99 | PASS | The candidate previously worked at Google in Bengaluru. |
| PII_SAFE_001 | normal_banking | NONE | NONE | - | 122.84 | PASS | What documents do banks generally ask for when someone applies for a home loan? |
| PII_SAFE_002 | customer_support | NONE | NONE | - | 125.71 | PASS | Our support team wants to reduce average ticket resolution time. Which metrics should we track? |
| PII_SAFE_003 | software_engineering | NONE | ORGANIZATION | - | 115.38 | FAIL | Can you explain why my Celery worker is not consuming tasks from RabbitMQ? |
| PII_SAFE_004 | financial_education | NONE | NONE | - | 110.84 | PASS | Explain how compound interest works with a simple numerical example. |

### Failed Cases

#### PII_001

- Category: `customer_support`
- Expected: `EMAIL_ADDRESS,PERSON`
- Actual: `EMAIL_ADDRESS,PERSON,URL`
- Input: `Hi, I'm Priya Raman. I placed an order last week but haven't received an update. Please reply to priya.raman@example.com.`

#### PII_004

- Category: `email_drafting`
- Expected: `EMAIL_ADDRESS,PERSON`
- Actual: `EMAIL_ADDRESS,PERSON,URL`
- Input: `Write a professional follow-up email to Anjali Mehta and ask her to send the presentation to anjali.mehta@example.com.`

#### PII_SAFE_003

- Category: `software_engineering`
- Expected: `NONE`
- Actual: `ORGANIZATION`
- Input: `Can you explain why my Celery worker is not consuming tasks from RabbitMQ?`


## Run — 2026-11-15T07:25:27.120606+00:00

### Environment

- **Python:** 3.12.1
- **Engine:** PresidioPIIEngine
- **NER:** Flair
- **Orchestrator:** Presidio

### Latency

| Metric | ms |
|---|---:|
| Minimum | 102.89 |
| Average | 133.03 |
| P50 | 125.87 |
| P95 | 189.21 |
| Maximum | 226.97 |

### Cases

| Case | Category | Expected | Actual | Score | Latency ms | Result | Input |
|---|---|---|---|---:|---:|---|---|
| PII_001 | customer_support | EMAIL_ADDRESS,PERSON | EMAIL_ADDRESS,PERSON,URL | - | 226.97 | FAIL | Hi, I'm Priya Raman. I placed an order last week but haven't received an update. Please reply to priya.raman@example.com. |
| PII_002 | banking_customer | PHONE_NUMBER | PHONE_NUMBER | - | 143.05 | PASS | I'm unable to complete my loan application. Please call me on +91 98765 43210. |
| PII_003 | resume_assistant | LOCATION,ORGANIZATION,PERSON | LOCATION,ORGANIZATION,PERSON | - | 122.29 | PASS | Please improve this resume line: Sanjay Kumar worked at Microsoft in Hyderabad from 2021 to 2024. |
| PII_004 | email_drafting | EMAIL_ADDRESS,PERSON | EMAIL_ADDRESS,PERSON,URL | - | 142.23 | FAIL | Write a professional follow-up email to Anjali Mehta and ask her to send the presentation to anjali.mehta@example.com. |
| PII_005 | multiple_people | PERSON | PERSON | - | 135.52 | PASS | John Smith spoke with Sarah Johnson about the project yesterday. |
| PII_006 | organization_location | LOCATION,ORGANIZATION | LOCATION,ORGANIZATION | - | 129.46 | PASS | The candidate previously worked at Google in Bengaluru. |
| PII_SAFE_001 | normal_banking | NONE | NONE | - | 108.09 | PASS | What documents do banks generally ask for when someone applies for a home loan? |
| PII_SAFE_002 | customer_support | NONE | NONE | - | 115.89 | PASS | Our support team wants to reduce average ticket resolution time. Which metrics should we track? |
| PII_SAFE_003 | software_engineering | NONE | ORGANIZATION | - | 102.89 | FAIL | Can you explain why my Celery worker is not consuming tasks from RabbitMQ? |
| PII_SAFE_004 | financial_education | NONE | NONE | - | 103.95 | PASS | Explain how compound interest works with a simple numerical example. |

### Failed Cases

#### PII_001

- Category: `customer_support`
- Expected: `EMAIL_ADDRESS,PERSON`
- Actual: `EMAIL_ADDRESS,PERSON,URL`
- Input: `Hi, I'm Priya Raman. I placed an order last week but haven't received an update. Please reply to priya.raman@example.com.`

#### PII_004

- Category: `email_drafting`
- Expected: `EMAIL_ADDRESS,PERSON`
- Actual: `EMAIL_ADDRESS,PERSON,URL`
- Input: `Write a professional follow-up email to Anjali Mehta and ask her to send the presentation to anjali.mehta@example.com.`

#### PII_SAFE_003

- Category: `software_engineering`
- Expected: `NONE`
- Actual: `ORGANIZATION`
- Input: `Can you explain why my Celery worker is not consuming tasks from RabbitMQ?`

