from csvfile import to_csv
from retry import with_retries


def email_invoice(db, mailer, order):
    customer = db.customer(order["customer_id"])
    attachment = to_csv(["order_id", "total_pence"], [[order["id"], order["total_pence"]]])
    with_retries(lambda: mailer.send(customer["email"], "Your invoice", attachment))
