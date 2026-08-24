import os

import requests


class RazorpayTestAdapter:
    def __init__(self):
        self.key_id = os.getenv("RAZORPAY_KEY_ID")
        self.key_secret = os.getenv("RAZORPAY_KEY_SECRET")

    def create_test_order(self, amount_rupees):
        """
        Uses Razorpay Orders API in Test Mode when credentials are configured.
        No live-money action is permitted by this demo.
        """
        if not self.key_id or not self.key_secret:
            return {
                "message": "Demo fallback: set RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET to use Test Mode."
            }

        url = "https://api.razorpay.com/v1/orders"
        payload = {"amount": int(amount_rupees * 100), "currency": "INR", "receipt": "agent-demo"}
        response = requests.post(url, auth=(self.key_id, self.key_secret), json=payload, timeout=8)
        response.raise_for_status()
        data = response.json()
        return {"message": f"Razorpay Test Order created: {data.get('id', 'unknown')}"}
