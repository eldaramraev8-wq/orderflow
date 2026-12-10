from dataclasses import dataclass
from typing import Protocol


class DiscountStrategy(Protocol):
    def apply(self, amount: float) -> float: ...


@dataclass(frozen=True, slots=True)
class PercentageDiscount:
    rate: float

    def apply(self, amount: float) -> float:
        return round(amount * (1 - self.rate), 2)


DISCOUNTS: dict[str, DiscountStrategy] = {
    "WELCOME": PercentageDiscount(0.10),
    "SAVE15": PercentageDiscount(0.15),
    "VIP": PercentageDiscount(0.20),
    "STUDENT": PercentageDiscount(0.05),
    "BLACKFRIDAY": PercentageDiscount(0.30),
}


def calculate_subtotal(items: list[object], promo_code: str | None = None) -> float:
    amount = round(sum(item.line_total for item in items), 2)
    strategy = DISCOUNTS.get((promo_code or "").upper())
    return strategy.apply(amount) if strategy else amount
