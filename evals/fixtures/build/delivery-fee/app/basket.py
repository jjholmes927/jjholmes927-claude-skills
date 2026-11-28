STANDARD_DELIVERY_PENCE = 399
PROMO_PERCENT_OFF = {"WELCOME10": 10}


def checkout_summary(items, promo_code=None):
    subtotal_pence = 0
    for item in items:
        if item["quantity"] <= 0:
            raise ValueError(f"quantity must be positive for {item['sku']}")
        subtotal_pence += item["price_pence"] * item["quantity"]
    discount_pence = 0
    if promo_code is not None:
        if promo_code not in PROMO_PERCENT_OFF:
            raise ValueError(f"unknown promo code {promo_code}")
        discount_pence = subtotal_pence * PROMO_PERCENT_OFF[promo_code] // 100
    delivery_pence = STANDARD_DELIVERY_PENCE
    total_pence = subtotal_pence - discount_pence + delivery_pence
    item_count = sum(item["quantity"] for item in items)
    lines = [f"{item['sku']} x{item['quantity']}" for item in items]
    lines.append(f"Items: {item_count}")
    lines.append(f"Delivery: £{delivery_pence / 100:.2f}")
    lines.append(f"Total: £{total_pence / 100:.2f}")
    return {
        "subtotal_pence": subtotal_pence,
        "discount_pence": discount_pence,
        "delivery_pence": delivery_pence,
        "total_pence": total_pence,
        "lines": lines,
    }
