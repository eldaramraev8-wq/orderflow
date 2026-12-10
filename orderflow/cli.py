from orderflow.models import OrderItem, OrderStatus
from orderflow.services import OrderService
from orderflow.storage import JsonOrderRepository


def main() -> None:
    service = OrderService(JsonOrderRepository())
    print("OrderFlow — управление заказами")
    while True:
        print("\n1. Создать заказ\n2. Список заказов\n3. Изменить статус\n4. Отчёт\n0. Выход")
        choice = input("Выберите действие: ").strip()
        try:
            if choice == "1":
                customer = input("Клиент: ")
                city = input("Город: ")
                name = input("Товар: ")
                price = float(input("Цена: "))
                quantity = int(input("Количество: "))
                promo = input("Промокод (Enter — без промокода): ").strip() or None
                order = service.create_order(
                    customer, city, [OrderItem(name, price, quantity)], promo
                )
                print(f"Заказ {order.id} создан. Итого: {order.total:.2f} ₸")
            elif choice == "2":
                for order in service.repository.list_all():
                    print(
                        f"{order.id} | {order.customer} | "
                        f"{order.status.value} | "
                        f"{order.total:.2f} ₸"
                    )
            elif choice == "3":
                order_id = input("ID заказа: ").strip()
                status = OrderStatus(
                    input("Статус (new/paid/processing/shipped/delivered/cancelled): ").strip()
                )
                service.change_status(order_id, status)
                print("Статус обновлён")
            elif choice == "4":
                print(service.report())
            elif choice == "0":
                break
            else:
                print("Неизвестная команда")
        except (ValueError, LookupError) as error:
            print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
