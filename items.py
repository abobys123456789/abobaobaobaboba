class Item:
    def __init__(self, name: str, weight: float):
        self.name=name
        self.weidht=weight

    def __str__(self):
        return f"{self.name} ({self.weidht} kg)"

