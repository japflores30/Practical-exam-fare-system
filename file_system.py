# CS3 Pair Assessment: Fare System
# Authors: (Ashton Brent Jerez)
# Authors: (Jo Adrian P. Flores)
# Section: (Sodium)
from abc import ABC, abstractmethod
class Vehicle(ABC):
    
    """Abstract base class for every public vehicle."""

    def __init__(self, plate_number, capacity):
        self.__plate_number = plate_number
        self.__capacity = capacity
        
    def get_plate_number(self):
        return self.__plate_number
        
    def set_plate_number(self, plate_number):
        self.__plate_number = plate_number
      
    def get_capacity(self):
         return self.__capacity
      
    def set_capacity(self, capacity):
        if type(capacity) == int and capacity > 0:
            self.__capacity = capacity
        else:
            print("Invalid capacity.")


    def get_capacity(self):
         return self.__capacity

    def set_capacity(self, capacity):
        if type(capacity) == int and capacity > 0:
            self.__capacity = capacity
        else:
            print("Invalid capacity.")
          
    @abstractmethod
    def compute_fare(self, distance_km):
        pass
    @abstractmethod
    def describe(self):
        pass
# ===== Jeepney class (Developer A) =====
class Jeepney(Vehicle):
    def __init__(self, plate_number, capacity,route):
        super().__init__(plate_number, capacity)
        self.__route = route

    def get_route(self):
        return self.__route

    def set_route(self,route):
        if route != 0:
            self.__route = route

    def compute_fare(self, distance_km):
        base_fare = 13
        base_km = 4
        rate_per_extra_km = 1.8

        if distance_km <= 0:
            return 0.0

        if distance_km <= base_km:
            return round(base_fare, 2)

        extra_km = distance_km - base_km
        total_fare = base_fare + (extra_km * rate_per_extra_km)
        return round(total_fare, 2)
    def describe(self):
        print(f"Jeepney {self.get_plate_number()} | Route: {self.get_route()} | Seats: {self.get_capacity()} ")

# ===== Tricycle class (Developer B) =====
class Tricycle(Vehicle):
    """Represents a public utility tricycle."""

    def __init__(self, plate_number, capacity, barangay):
        super().__init__(plate_number, capacity)
        self.__barangay = barangay

    def get_barangay(self):
        return self.__barangay

    def set_barangay(self, barangay):
        self.__barangay = barangay

    def compute_fare(self, distance_km):
        if distance_km <= 2:
            return 20.00
        return 20.00 + (distance_km - 2) * 5.00

    def describe(self):
        return (
            f"Tricycle Plate: {self.get_plate_number()}, "
            f"Capacity: {self.get_capacity()}, "
            f"Barangay: {self.__barangay}]"
        )
# ===== Test code (Part 6 only) =====
jeep = Jeepney("NXT 4521", 22, "Cubao - Quiapo")
trike = Tricycle("TRX 108", 3, "San Isidro")

print(jeep.describe())
print(f"Jeepney fare, 3 km: {jeep.compute_fare(3):.2f}")
print(f"Jeepney fare, 10 km: {jeep.compute_fare(10):.2f}")

print(trike.describe())
print(f"Tricycle fare, 2 km: {trike.compute_fare(2):.2f}")
print(f"Tricycle fare, 5 km: {trike.compute_fare(5):.2f}")
