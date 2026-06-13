"""Vehicle Factory module - Implements the Factory Method design pattern.

The Factory Method pattern centralizes vehicle object creation, eliminating
the scattered if-else chains that previously existed inside ParkingLot.park().
This makes the system easily extensible — adding a new vehicle type only
requires creating a new Factory subclass, without modifying existing code
(Open/Closed Principle).

Pattern: Factory Method (Creational - Gang of Four)

Structure:
    VehicleFactory (Abstract Creator)
    ├── CarFactory            → creates Car instances
    ├── MotorcycleFactory     → creates Motorcycle instances
    ├── ElectricCarFactory    → creates ElectricCar instances
    └── ElectricBikeFactory   → creates ElectricBike instances

Usage Example:
    factory = VehicleFactory.get_factory(is_electric=True, is_motorcycle=False)
    vehicle = factory.create_vehicle("ABC-123", "Tesla", "Model 3", "Red")
    # vehicle is an ElectricCar instance
"""

from abc import ABC, abstractmethod
from models.vehicle import Car, Motorcycle, ElectricCar, ElectricBike


class VehicleFactory(ABC):
    """Abstract factory defining the interface for creating vehicle objects.

    Each concrete factory subclass implements create_vehicle() to instantiate
    a specific type of vehicle. The static get_factory() method provides a
    convenient way to select the right factory based on vehicle characteristics.
    """

    @abstractmethod
    def create_vehicle(self, registration_number, make, model, color):
        """Create and return a new vehicle instance.

        Args:
            registration_number (str): Vehicle registration/license plate number.
            make (str): Vehicle manufacturer.
            model (str): Vehicle model name.
            color (str): Vehicle color.

        Returns:
            Vehicle: A new vehicle instance of the appropriate type.
        """
        pass

    @staticmethod
    def get_factory(is_electric, is_motorcycle):
        """Select and return the appropriate concrete factory.

        This convenience method encapsulates the selection logic, so callers
        don't need to know about the individual factory classes.

        Args:
            is_electric (bool): True if the vehicle is electric.
            is_motorcycle (bool): True if the vehicle is a motorcycle/bike.

        Returns:
            VehicleFactory: The appropriate concrete factory instance.
        """
        if is_electric:
            return ElectricBikeFactory() if is_motorcycle else ElectricCarFactory()
        else:
            return MotorcycleFactory() if is_motorcycle else CarFactory()


class CarFactory(VehicleFactory):
    """Concrete factory for creating regular Car instances."""

    def create_vehicle(self, registration_number, make, model, color):
        return Car(registration_number, make, model, color)


class MotorcycleFactory(VehicleFactory):
    """Concrete factory for creating regular Motorcycle instances."""

    def create_vehicle(self, registration_number, make, model, color):
        return Motorcycle(registration_number, make, model, color)


class ElectricCarFactory(VehicleFactory):
    """Concrete factory for creating ElectricCar instances."""

    def create_vehicle(self, registration_number, make, model, color):
        return ElectricCar(registration_number, make, model, color)


class ElectricBikeFactory(VehicleFactory):
    """Concrete factory for creating ElectricBike instances."""

    def create_vehicle(self, registration_number, make, model, color):
        return ElectricBike(registration_number, make, model, color)
