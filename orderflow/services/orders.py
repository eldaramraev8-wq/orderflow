from uuid import uuid4

from orderflow.models import Order, OrderItem, OrderStatus
from orderflow.services.delivery import calculate_delivery
from orderflow.services.pricing import calculate_subtotal
from orderflow.storage.repository import OrderRepository


class OrderService:
    def __init__(self, repository: OrderRepository) -> None:
        self.repository = repository

    def create_order(
        self,
        customer: str,
        city: str,
        items: list[OrderItem],
        promo_code: str | None = None,
    ) -> Order:
        if not customer.strip():
            raise ValueError("Имя клиента обязательно")
        if not city.strip():
            raise ValueError("Город обязателен")
        if not items:
            raise ValueError("Добавьте хотя бы один товар")
        subtotal = calculate_subtotal(items, promo_code)
        delivery = calculate_delivery(city, subtotal)
        order = Order(
            id=uuid4().hex[:10],
            customer=customer.strip(),
            city=city.strip(),
            items=items,
            subtotal=subtotal,
            delivery=delivery,
            total=round(subtotal + delivery, 2),
            promo_code=promo_code.upper() if promo_code else None,
        )
        self.repository.save(order)
        return order

    def change_status(self, order_id: str, status: OrderStatus) -> Order:
        order = self.repository.get(order_id)
        if order is None:
            raise LookupError("Заказ не найден")
        if order.status is OrderStatus.CANCELLED:
            raise ValueError("Отменённый заказ нельзя изменить")
        if order.status is OrderStatus.DELIVERED and status is not OrderStatus.CANCELLED:
            raise ValueError("Доставленный заказ нельзя изменить")
        if order.status is OrderStatus.PAID and status is OrderStatus.NEW:
            raise ValueError("Нельзя вернуть оплаченный заказ в новый")
        order.status = status
        self.repository.save(order)
        return order

    def cancel_order(self, order_id: str) -> Order:
        order = self.repository.get(order_id)
        if order is None:
            raise LookupError("Заказ не найден")
        if order.status in {OrderStatus.SHIPPED, OrderStatus.DELIVERED}:
            raise ValueError("Нельзя отменить отправленный или доставленный заказ")
        order.status = OrderStatus.CANCELLED
        self.repository.save(order)
        return order

    def report(self) -> dict[str, float | int]:
        orders = self.repository.list_all()
        active = [order for order in orders if order.status is not OrderStatus.CANCELLED]
        return {
            "count": len(orders),
            "active_count": len(active),
            "cancelled_count": len(orders) - len(active),
            "revenue": round(sum(order.total for order in active), 2),
        }
