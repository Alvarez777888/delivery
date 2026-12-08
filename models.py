from dataclasses import dataclass


@dataclass
class Order:
    order_id: str
    zone: str
    weight: float
    status: str


@dataclass
class CourierData:
    courier_id: str
    zone: str
    battery: int
    status: str
