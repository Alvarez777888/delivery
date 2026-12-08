from base_agent import DeliveryAgent
from models import Order, CourierData


class DeliveryCoordinator:
    """Координатор взаимодействия агентов доставки."""

    def __init__(self, agents: list[DeliveryAgent]):
        self.agents = agents

    def process_order(self, order: Order, courier: CourierData) -> None:
        print(f"=== Обработка заявки {order.order_id} (Курьер: {courier.courier_id}) ===")
        results = []

        for agent in self.agents:
            res = agent.evaluate(order, courier)
            results.append(res)
            print(f"Роль агента: {res['role']} ({res['agent']})")
            print(f"Принятое решение: {res['decision']}")
            print(f"Причина решения: {res['reason']}\n")

        all_approved = all(r["decision"] == "Одобрить" for r in results)
        recommendation = (
            f"Назначить заявку {order.order_id} курьеру {courier.courier_id}."
            if all_approved
            else f"Отложить или переназначить заявку {order.order_id} (есть замечания агентов)."
        )
        print(f"Итоговая рекомендация по заявке: {recommendation}")
        print("-" * 60 + "\n")
