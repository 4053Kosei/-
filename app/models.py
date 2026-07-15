from dataclasses import dataclass

@dataclass
class Part:
    name: str
    category: str
    price: int
    spec: dict