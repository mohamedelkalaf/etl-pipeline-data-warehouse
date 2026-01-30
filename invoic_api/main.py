from fastapi import FastAPI
import random
from datetime import datetime, timedelta

app = FastAPI(title="Fake Billing API")

# Generate fake invoices
def generate_invoices(n=100):

    data = []

    for i in range(1, n+1):

        amount = round(random.uniform(50, 500), 2)
        tax = round(amount * 0.14, 2)

        invoice = {
            "invoice_id": i,
            "customer_id": random.randint(1, 500),
            "order_id": random.randint(1, 2000),

            "amount": amount,
            "tax": tax,
            "total": round(amount + tax, 2),

            "status": random.choice([
                "paid", "pending", "cancelled"
            ]),

            "payment_method": random.choice([
                "visa", "cash", "wallet"
            ]),

            "issued_date": (
                datetime.now()
                - timedelta(days=random.randint(1, 365))
            ).strftime("%Y-%m-%d")
        }

        data.append(invoice)

    return data


INVOICES = generate_invoices(500)


@app.get("/api/invoices")
def get_invoices(limit: int = 50, offset: int = 0):

    return {
        "total": len(INVOICES),
        "data": INVOICES[offset: offset + limit]
    }
