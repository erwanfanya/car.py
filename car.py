class Vehicle:
    def __init__(self, capacity):
        self.capacity = capacity

    def fare(self):
        return self.capacity * 100

class Bus(Vehicle):
    def fare(self):
        # Base fare + 10% maintenance
        return super().fare() * 1.1

# Usage
bus = Bus(50)
print(bus.fare())  # Output: 5500.0
