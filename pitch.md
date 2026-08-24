# 5-Minute Pitch — Merchant Growth Agent

## 0:00–0:35 — Problem

Merchants do not lose revenue only because customers do not want to buy. Revenue leaks out through abandoned checkouts and failed payments. The merchant sees the problem, but still has to decide what to do and then execute it.

## 0:35–1:20 — Solution

Merchant Growth Agent closes that loop. It continuously turns payment events into explainable revenue opportunities, recommends the next action, and executes only bounded actions that are safe to automate.

## 1:20–2:20 — Live demo

Open the dashboard.

Say:
“Here the agent has observed a small synthetic merchant stream. It has identified abandoned carts and a failed payment. Instead of giving the merchant a generic AI summary, it gives a concrete recommendation: what happened, how much revenue is at risk, and what action is allowed.”

Click an abandoned-cart action.

Point to:
“Notice the 10% maximum discount gate. The agent cannot invent a larger discount or move arbitrary money.”

## 2:20–3:15 — Razorpay integration

“Payment recovery is connected through a Razorpay Test Mode adapter. When Test Mode credentials are configured, the agent creates a test order through the Orders API. There is no live-money action.”

Execute the payment recovery action.

## 3:15–4:10 — Safety and auditability

“This is where the agent becomes production-minded. Every action is explainable and logged. We have bounded policies, human gating, Test Mode-only payment execution, and graceful failure.”

Trigger the fallback if credentials are absent:
“If the payment API is unavailable, the agent stops safely and records the failure instead of repeatedly attempting an unknown financial action.”

## 4:10–4:45 — Why this matters

“The key metric is not how fluent the AI sounds. It is how much recoverable revenue it can identify and safely act on. The same architecture can expand to failed subscriptions, checkout drop-off, upsell opportunities and campaign orchestration.”

## 4:45–5:00 — Close

“Merchant Growth Agent turns payment telemetry into bounded, auditable revenue actions. The goal is simple: find money slipping away, explain why, and recover it safely.”
