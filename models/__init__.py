"""Models package - Contains vehicle data models and the Factory Method pattern.

Modules:
    vehicle: Vehicle class hierarchy (Vehicle, Car, Motorcycle, ElectricVehicle, etc.)
    vehicle_factory: Factory Method pattern for creating vehicle instances.
"""

from models.vehicle import (
    Vehicle,
    Car,
    Motorcycle,
    ElectricVehicle,
    ElectricCar,
    ElectricBike,
)
from models.vehicle_factory import VehicleFactory
