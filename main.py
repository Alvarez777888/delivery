from models import Order, CourierData
from roles import Dispatcher, BatteryMonitor, Courier
from coordinator import DeliveryCoordinator


def main() -> None:
    orders = [
        Order(order_id="ORD-101", zone="center", weight=4.5, status="new"),
        Order(order_id="ORD-102", zone="north", weight=3.0, status="new"),
    ]

    couriers = [
        CourierData(courier_id="C-01", zone="center", battery=65, status="OK"),
        CourierData(courier_id="C-02", zone="north", battery=15, status="ok"),
    ]

    agents = [
        Dispatcher(name="Алексей"),
        BatteryMonitor(name="Модуль-БМС-1", min_battery=20),
        Courier(name="Дмитрий", max_weight=10.0),
    ]

    coordinator = DeliveryCoordinator(agents)
    coordinator.process_order(orders[0], couriers[0])
    coordinator.process_order(orders[1], couriers[1])


if __name__ == "__main__":
    main()
