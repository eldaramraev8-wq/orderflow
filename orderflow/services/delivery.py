CITY_FEES: dict[str, float] = {
    "almaty": 700.0,
    "astana": 1000.0,
    "shymkent": 900.0,
    "karaganda": 1100.0,
    "aktau": 1500.0,
}
FREE_DELIVERY_THRESHOLD = 50_000.0
HALF_DELIVERY_THRESHOLD = 30_000.0
DEFAULT_DELIVERY_FEE = 2_000.0


def calculate_delivery(city: str, subtotal: float) -> float:
    if subtotal < 0:
        raise ValueError("Сумма заказа не может быть отрицательной")
    if subtotal >= FREE_DELIVERY_THRESHOLD:
        return 0.0
    fee = CITY_FEES.get(city.strip().lower(), DEFAULT_DELIVERY_FEE)
    if subtotal > HALF_DELIVERY_THRESHOLD:
        return round(fee / 2, 2)
    return fee
