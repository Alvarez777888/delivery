from base_agent import DeliveryAgent
from models import Order, CourierData


class Dispatcher(DeliveryAgent):
    """Диспетчер: проверяет статус заявки и соответствие зоны."""

    def __init__(self, name: str):
        super().__init__(name=name, role="Диспетчер")

    def evaluate(self, order: Order, courier: CourierData) -> dict:
        if order.status.lower() != "new":
            return self.log_decision(
                order.order_id,
                "Отклонить",
                f"Статус заявки '{order.status}' не позволяет взять её в работу (ожидается 'new').",
            )
        if order.zone != courier.zone:
            return self.log_decision(
                order.order_id,
                "Отклонить",
                f"Зона заявки ({order.zone}) не совпадает с зоной курьера ({courier.zone}).",
            )
        return self.log_decision(
            order.order_id,
            "Одобрить",
            f"Заявка активна, зона '{order.zone}' совпадает с зоной курьера.",
        )


class BatteryMonitor(DeliveryAgent):
    """Контролёр заряда: проверяет уровень заряда транспорта курьера."""

    def __init__(self, name: str, min_battery: int = 20):
        super().__init__(name=name, role="Контролёр заряда")
        self.min_battery = min_battery

    def evaluate(self, order: Order, courier: CourierData) -> dict:
        if courier.battery < self.min_battery:
            return self.log_decision(
                order.order_id,
                "Отклонить",
                f"Заряд батареи {courier.battery}% ниже минимального порога {self.min_battery}%.",
            )
        return self.log_decision(
            order.order_id,
            "Одобрить",
            f"Заряд батареи {courier.battery}% достаточен для выполнения рейса.",
        )


class Courier(DeliveryAgent):
    """Курьер: проверяет собственный статус доступности и грузоподъёмность."""

    def __init__(self, name: str, max_weight: float):
        super().__init__(name=name, role="Курьер")
        self.max_weight = max_weight

    def evaluate(self, order: Order, courier: CourierData) -> dict:
        if courier.status.lower() != "ok":
            return self.log_decision(
                order.order_id,
                "Отклонить",
                f"Статус курьера '{courier.status}' не позволяет принять заказ.",
            )
        if order.weight > self.max_weight:
            return self.log_decision(
                order.order_id,
                "Отклонить",
                f"Вес груза {order.weight} кг превышает лимит курьера ({self.max_weight} кг).",
            )
        return self.log_decision(
            order.order_id,
            "Одобрить",
            f"Курьер свободен, вес груза {order.weight} кг в пределах нормы.",
        )
