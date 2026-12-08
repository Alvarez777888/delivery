from abc import ABC, abstractmethod
from models import Order, CourierData


class DeliveryAgent(ABC):
    """Базовый класс агента системы доставки."""

    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.decision_log: list[dict] = []

    def log_decision(self, order_id: str, decision: str, reason: str) -> dict:
        record = {
            "role": self.role,
            "agent": self.name,
            "order_id": order_id,
            "decision": decision,
            "reason": reason,
        }
        self.decision_log.append(record)
        return record

    @abstractmethod
    def evaluate(self, order: Order, courier: CourierData) -> dict:
        pass
