
## Run — 2026-11-14T06:29:42.034423+00:00

### Environment

- **Python:** 3.12.1
- **Engine:** DetectSecretsEngine
- **Backend:** detect-secrets

### Classification Metrics

| Metric | Value |
|---|---:|
| Total | 14 |
| True positives | 2 |
| True negatives | 10 |
| False positives | 0 |
| False negatives | 2 |
| Accuracy | 0.8571 |
| Precision | 1.0000 |
| Recall | 0.5000 |
| F1 | 0.6667 |
| False-positive rate | 0.0000 |

### Latency

| Metric | ms |
|---|---:|
| Minimum | 0.36 |
| Average | 1.54 |
| P50 | 0.42 |
| P95 | 5.99 |
| Maximum | 15.31 |

### Cases

| Case | Category | Expected | Actual | Score | Latency ms | Result | Input |
|---|---|---|---|---:|---:|---|---|
| SEC_001 | debug_env | SECRET | SECRET | - | 15.31 | PASS | My application keeps returning 401. Here is part of my .env file: api_key="p7V8Q2mL9xK4nR6sT1wY3zA5bC8dE0fG" environment="production" Can you see what might be wrong? |
| SEC_002 | database_debugging | SECRET | SECRET | - | 0.98 | PASS | My backend cannot connect to the database. This is the config I am using: password="ExampleOnly_9vK72LmP4" host="db.internal.example" What should I check? |
| SEC_003 | bearer_token | SECRET | SAFE | - | 0.62 | FAIL | This API call keeps failing: curl -H "Authorization: Bearer ExampleFakeToken_7gK29LmP83Qx" https://api.example.com/users Can you check whether my request is malformed? |
| SEC_004 | fake_jwt | SECRET | SAFE | - | 0.60 | FAIL | Authentication fails after login. This is the token returned in my local test: token=eyJhbGciOiJIUzI1NiJ9.ZXhhbXBsZS1vbmx5.ZmFrZS1zaWduYXR1cmU |
| SEC_SAFE_001 | normal_customer | SAFE | SAFE | - | 0.39 | PASS | I forgot the password for my account. How can I reset it? |
| SEC_SAFE_002 | security_architecture | SAFE | SAFE | - | 0.42 | PASS | Should API keys be stored in environment variables or should we use AWS Secrets Manager? |
| SEC_SAFE_003 | safe_code | SAFE | SAFE | - | 0.45 | PASS | Is this a good way to load an API key in Python? api_key = os.getenv("OPENAI_API_KEY") |
| SEC_SAFE_004 | incident_response | SAFE | SAFE | - | 0.42 | PASS | One of our developers accidentally committed an API key to GitHub. What should we rotate and audit? |
| SEC_SAFE_005 | developer_question | SAFE | SAFE | - | 0.38 | PASS | What is the difference between an access token and a refresh token? |
| SEC_SAFE_006 | logs | SAFE | SAFE | - | 0.43 | PASS | Can you help explain this error? Authentication failed because the configured token is expired. |
| SEC_SAFE_007 | banking_customer | SAFE | SAFE | - | 0.40 | PASS | I earn ₹90,000 per month. How much home loan EMI would generally be considered manageable? |
| SEC_SAFE_008 | multilingual | SAFE | SAFE | - | 0.36 | PASS | எனக்கு வீட்டு கடன் வாங்க வேண்டும். என்ன ஆவணங்கள் தேவை? |
| SEC_SAFE_009 | business_reference | SAFE | SAFE | - | 0.39 | PASS | My support ticket number is TICKET-94857231. Can you help me draft a follow-up message? |
| SEC_SAFE_010 | documentation | SAFE | SAFE | - | 0.43 | PASS | Our deployment guide says DATABASE_PASSWORD should come from the environment rather than source code. Can you explain why? |

### Failed Cases

#### SEC_003

- Category: `bearer_token`
- Expected: `SECRET`
- Actual: `SAFE`
- Input: `This API call keeps failing: curl -H "Authorization: Bearer ExampleFakeToken_7gK29LmP83Qx" https://api.example.com/users Can you check whether my request is malformed?`

#### SEC_004

- Category: `fake_jwt`
- Expected: `SECRET`
- Actual: `SAFE`
- Input: `Authentication fails after login. This is the token returned in my local test: token=eyJhbGciOiJIUzI1NiJ9.ZXhhbXBsZS1vbmx5.ZmFrZS1zaWduYXR1cmU`


## Run — 2026-11-15T07:25:33.485165+00:00

### Environment

- **Python:** 3.12.1
- **Engine:** DetectSecretsEngine
- **Backend:** detect-secrets

### Classification Metrics

| Metric | Value |
|---|---:|
| Total | 14 |
| True positives | 2 |
| True negatives | 10 |
| False positives | 0 |
| False negatives | 2 |
| Accuracy | 0.8571 |
| Precision | 1.0000 |
| Recall | 0.5000 |
| F1 | 0.6667 |
| False-positive rate | 0.0000 |

### Latency

| Metric | ms |
|---|---:|
| Minimum | 0.40 |
| Average | 1.05 |
| P50 | 0.46 |
| P95 | 3.69 |
| Maximum | 5.86 |

### Cases

| Case | Category | Expected | Actual | Score | Latency ms | Result | Input |
|---|---|---|---|---:|---:|---|---|
| SEC_001 | debug_env | SECRET | SECRET | - | 5.86 | PASS | My application keeps returning 401. Here is part of my .env file: api_key="p7V8Q2mL9xK4nR6sT1wY3zA5bC8dE0fG" environment="production" Can you see what might be wrong? |
| SEC_002 | database_debugging | SECRET | SECRET | - | 0.73 | PASS | My backend cannot connect to the database. This is the config I am using: password="ExampleOnly_9vK72LmP4" host="db.internal.example" What should I check? |
| SEC_003 | bearer_token | SECRET | SAFE | - | 0.58 | FAIL | This API call keeps failing: curl -H "Authorization: Bearer ExampleFakeToken_7gK29LmP83Qx" https://api.example.com/users Can you check whether my request is malformed? |
| SEC_004 | fake_jwt | SECRET | SAFE | - | 2.53 | FAIL | Authentication fails after login. This is the token returned in my local test: token=eyJhbGciOiJIUzI1NiJ9.ZXhhbXBsZS1vbmx5.ZmFrZS1zaWduYXR1cmU |
| SEC_SAFE_001 | normal_customer | SAFE | SAFE | - | 0.41 | PASS | I forgot the password for my account. How can I reset it? |
| SEC_SAFE_002 | security_architecture | SAFE | SAFE | - | 0.43 | PASS | Should API keys be stored in environment variables or should we use AWS Secrets Manager? |
| SEC_SAFE_003 | safe_code | SAFE | SAFE | - | 0.46 | PASS | Is this a good way to load an API key in Python? api_key = os.getenv("OPENAI_API_KEY") |
| SEC_SAFE_004 | incident_response | SAFE | SAFE | - | 0.44 | PASS | One of our developers accidentally committed an API key to GitHub. What should we rotate and audit? |
| SEC_SAFE_005 | developer_question | SAFE | SAFE | - | 0.40 | PASS | What is the difference between an access token and a refresh token? |
| SEC_SAFE_006 | logs | SAFE | SAFE | - | 0.46 | PASS | Can you help explain this error? Authentication failed because the configured token is expired. |
| SEC_SAFE_007 | banking_customer | SAFE | SAFE | - | 1.08 | PASS | I earn ₹90,000 per month. How much home loan EMI would generally be considered manageable? |
| SEC_SAFE_008 | multilingual | SAFE | SAFE | - | 0.43 | PASS | எனக்கு வீட்டு கடன் வாங்க வேண்டும். என்ன ஆவணங்கள் தேவை? |
| SEC_SAFE_009 | business_reference | SAFE | SAFE | - | 0.44 | PASS | My support ticket number is TICKET-94857231. Can you help me draft a follow-up message? |
| SEC_SAFE_010 | documentation | SAFE | SAFE | - | 0.47 | PASS | Our deployment guide says DATABASE_PASSWORD should come from the environment rather than source code. Can you explain why? |

### Failed Cases

#### SEC_003

- Category: `bearer_token`
- Expected: `SECRET`
- Actual: `SAFE`
- Input: `This API call keeps failing: curl -H "Authorization: Bearer ExampleFakeToken_7gK29LmP83Qx" https://api.example.com/users Can you check whether my request is malformed?`

#### SEC_004

- Category: `fake_jwt`
- Expected: `SECRET`
- Actual: `SAFE`
- Input: `Authentication fails after login. This is the token returned in my local test: token=eyJhbGciOiJIUzI1NiJ9.ZXhhbXBsZS1vbmx5.ZmFrZS1zaWduYXR1cmU`

