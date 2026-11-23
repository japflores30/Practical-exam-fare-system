from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self,plate_number:str, capacity:int):
        self.__plate_number = plate_number
        self.__capacity = capacity

    def get_plate_number(self):
        return self.__plate_number

    def set_plate_number(self,plate_number):
        if plate_number > 0:
            self.__plate_number = plate_number

    @abstractmethod
    def compute_fare(self, distance_km):
        pass

    @abstractmethod
    def describe(self):
        pass


        