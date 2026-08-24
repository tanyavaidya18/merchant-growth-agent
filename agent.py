from datetime import datetime

from razorpay_adapter import RazorpayTestAdapter


class MerchantGrowthAgent:
    """
    Explainable, bounded merchant-growth agent.
    Uses synthetic merchant data and optionally Razorpay Test Mode.
    Every action is gated, explainable and written to an audit trail.
    """

    def __init__(self):
        self.adapter = RazorpayTestAdapter()
        self.orders = [
            {"id": "ORD-101", "customer": "Aarav", "amount": 1299, "status": "paid", "product": "Sneakers"},
            {"id": "ORD-102", "customer": "Isha", "amount": 899, "status": "paid", "product": "Hoodie"},
            {"id": "ORD-103", "customer": "Kabir", "amount": 1599, "status": "abandoned", "product": "Sneakers"},
            {"id": "ORD-104", "customer": "Meera", "amount": 699, "status": "failed", "product": "Cap"},
            {"id": "ORD-105", "customer": "Riya", "amount": 2499, "status": "abandoned", "product": "Jacket"},
            {"id": "ORD-106", "customer": "Dev", "amount": 1199, "status": "paid", "product": "Sneakers"},
        ]
        self.audit = []
        self.last_failure = None

    def metrics(self):
        total = sum(o["amount"] for o in self.orders)
        recovered = sum(x.get("recovered", 0) for x in self.audit)
        at_risk = sum(
            o["amount"] for o in self.orders
            if o["status"] in ("abandoned", "failed") and not o.get("actioned")
        )
        opportunities = sum(
            o["status"] in ("abandoned", "failed") and not o.get("actioned")
            for o in self.orders
        )
        return {
            "revenue": total,
            "at_risk": at_risk,
            "recovered": recovered,
            "opportunities": opportunities,
        }

    def recommendations(self):
        recs = []
        for o in self.orders:
            if o.get("actioned"):
                continue
            if o["status"] == "abandoned":
                recs.append({
                    "type": "Cart Recovery",
                    "customer": o["customer"],
                    "order": o["id"],
                    "amount": o["amount"],
                    "reason": f"₹{o['amount']:,} checkout value is at risk; customer abandoned {o['product']}.",
                    "action": "Send a bounded recovery offer (10% max discount).",
                    "risk": "Low",
                })
            elif o["status"] == "failed":
                recs.append({
                    "type": "Payment Recovery",
                    "customer": o["customer"],
                    "order": o["id"],
                    "amount": o["amount"],
                    "reason": f"Payment failed for {o['product']}; retry can recover ₹{o['amount']:,}.",
                    "action": "Create a retry payment link in Test Mode.",
                    "risk": "Low",
                })
        return recs

    def execute(self, idx):
        recs = self.recommendations()
        if idx < 0 or idx >= len(recs):
            return {"ok": False, "error": "Recommendation not found."}

        r = recs[idx]
        order = next(o for o in self.orders if o["id"] == r["order"])

        # Bounded action gate: no arbitrary amount, no live payment.
        if r["type"] == "Cart Recovery":
            recovered = round(r["amount"] * 0.90)
            event = {
                "time": datetime.now().strftime("%H:%M:%S"),
                "action": "Cart recovery offer",
                "order": r["order"],
                "status": "SUCCESS",
                "recovered": recovered,
                "detail": "10% maximum discount applied in simulation.",
            }
            order["actioned"] = True
        else:
            try:
                result = self.adapter.create_test_order(r["amount"])
                event = {
                    "time": datetime.now().strftime("%H:%M:%S"),
                    "action": "Test-mode retry order",
                    "order": r["order"],
                    "status": "SUCCESS",
                    "recovered": 0,
                    "detail": result["message"],
                }
                order["actioned"] = True
            except Exception as exc:
                self.last_failure = str(exc)
                event = {
                    "time": datetime.now().strftime("%H:%M:%S"),
                    "action": "Test-mode retry order",
                    "order": r["order"],
                    "status": "GRACEFUL_FAILURE",
                    "recovered": 0,
                    "detail": "Razorpay Test Mode unavailable; action safely stopped and logged.",
                }
                # Not marked as actioned: a graceful failure leaves the
                # opportunity open so it can be retried once Test Mode
                # credentials are available.

        self.audit.insert(0, event)
        return {"ok": True, "event": event}

    def reset(self):
        self.audit.clear()
        self.last_failure = None
        for order in self.orders:
            order.pop("actioned", None)
