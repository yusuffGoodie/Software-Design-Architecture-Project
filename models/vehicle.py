"""Vehicle module - Contains the vehicle class hierarchy for the Parking Lot Manager.

This module defines the base Vehicle class and all its subclasses. The hierarchy
is unified: ElectricVehicle extends Vehicle with charging capabilities, and
ElectricCar/ElectricBike properly inherit from ElectricVehicle.

Design Fixes Applied:
    - ElectricVehicle now inherits from Vehicle (eliminates duplicate attributes)
    - ElectricCar and ElectricBike properly inherit from ElectricVehicle
    - Uses super().__init__() instead of old-style Parent.__init__(self, ...)
    - Removed dead code (Truck, Bus classes that were never used)
    - Added ABC abstract base class for Vehicle to enforce get_type() contract
    - Replaced un-Pythonic getter methods with direct attribute access
    - Added comprehensive docstrings
"""

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Base class for all vehicles in the parking system.

    Attributes:
        registration_number (str): The vehicle's registration/license plate number.
        make (str): The vehicle manufacturer (e.g., 'Toyota', 'Tesla').
        model (str): The vehicle model (e.g., 'Camry', 'Model 3').
        color (str): The vehicle color.
    """

    def __init__(self, registration_number, make, model, color):
        """Initialize a vehicle with its identifying attributes.

        Args:
            registration_number (str): Vehicle registration/license plate number.
            make (str): Vehicle manufacturer name.
            model (str): Vehicle model name.
            color (str): Vehicle color.
        """
        self.registration_number = registration_number
        self.make = make
        self.model = model
        self.color = color

    @abstractmethod
    def get_type(self):
        """Return the type of vehicle as a human-readable string.

        Returns:
            str: The vehicle type (e.g., 'Car', 'Motorcycle', 'Electric Car').
        """
        pass

    def __str__(self):
        """Return a human-readable string representation of the vehicle."""
        return f"{self.color} {self.make} {self.model} ({self.registration_number})"


class Car(Vehicle):
    """Represents a regular (non-electric) car."""

    def get_type(self):
        return "Car"


class Motorcycle(Vehicle):
    """Represents a regular (non-electric) motorcycle."""

    def get_type(self):
        return "Motorcycle"


class ElectricVehicle(Vehicle):
    """Base class for electric vehicles, extending Vehicle with charge tracking.

    This class inherits all attributes from Vehicle and adds an EV-specific
    charge attribute for tracking battery level.

    Attributes:
        charge (int): Current battery charge percentage (0-100). Defaults to 0.
    """

    def __init__(self, registration_number, make, model, color):
        """Initialize an electric vehicle with charge level set to 0.

        Args:
            registration_number (str): Vehicle registration/license plate number.
            make (str): Vehicle manufacturer name.
            model (str): Vehicle model name.
            color (str): Vehicle color.
        """
        super().__init__(registration_number, make, model, color)
        self.charge = 0


class ElectricCar(ElectricVehicle):
    """Represents an electric car (e.g., Tesla Model 3, Nissan Leaf)."""

    def get_type(self):
        return "Electric Car"


class ElectricBike(ElectricVehicle):
    """Represents an electric motorcycle/bike (e.g., Zero SR/F)."""

    def get_type(self):
        return "Electric Motorcycle"
