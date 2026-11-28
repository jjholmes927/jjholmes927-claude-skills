class FakeDB:
    def __init__(self, orders, customers):
        self.orders = orders
        self.customers = customers
        self.query_count = 0

    def open_orders(self):
        self.query_count += 1
        return [order for order in self.orders if order["status"] == "open"]

    def customer(self, customer_id):
        self.query_count += 1
        return self.customers[customer_id]

    def customers_by_id(self, customer_ids):
        self.query_count += 1
        return {customer_id: self.customers[customer_id] for customer_id in set(customer_ids)}
