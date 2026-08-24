# Merchant Growth Agent

A student build for the Razorpay AI Buildathon — Track 01: **AI Growth & Agentic Commerce**.

## What it does

The agent monitors a synthetic merchant order stream, identifies abandoned checkouts and failed payments, explains why each opportunity matters, and proposes a bounded recovery action.

The demo intentionally separates **reasoning** from **execution**:
- recommendations are explainable
- actions are human-gated
- cart offers are capped at 10%
- payment actions are Test Mode only
- every execution is recorded in an audit trail
- API failures stop safely rather than retrying blindly

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Optional Razorpay Test Mode

Create Test Mode API credentials and set:

```bash
RAZORPAY_KEY_ID=rzp_test_...
RAZORPAY_KEY_SECRET=...
```

The adapter calls the Razorpay Orders API only when these variables exist. Otherwise it uses a safe demo fallback.

## Architecture

```text
Synthetic merchant events
        ↓
Opportunity detector
        ↓
Explainable growth agent
        ↓
Bounded action policy
        ↓
Razorpay Test Mode adapter
        ↓
Audit trail + graceful failure
```

## Demo story

1. Show ₹4,000+ revenue observed and revenue at risk.
2. Explain an abandoned cart recommendation.
3. Execute the bounded 10% recovery action.
4. Show the audit trail.
5. Execute the failed-payment action with Test Mode credentials, or demonstrate the safe fallback.
6. Explain why no live-money or arbitrary action is allowed.

## Important

This is a prototype for the buildathon. It does not process live money.
