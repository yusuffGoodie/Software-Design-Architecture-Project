"""Parking Lot module - Core business logic for the Parking Lot Manager.

This module contains the ParkingLevel and ParkingLot classes which handle
all parking operations. The business logic is fully separated from the GUI,
following the Single Responsibility Principle.

Key Design Decisions:
    - ParkingLot supports multiple levels/floors (multi-level parking)
    - Parking operations are delegated to Strategy objects (Strategy Pattern)
    - Vehicle creation is delegated to Factory objects (Factory Method Pattern)
    - No GUI or Tkinter references exist in this module
    - All search methods return data — the caller decides how to display it
"""

from parking.parking_strategy import (
    RegularParkingStrategy,
    EVParkingStrategy,
    EMPTY_SLOT,
)
from models.vehicle_factory import VehicleFactory


class ParkingLevel:
    """Represents a single floor/level in a parking structure.

    Each level maintains separate slot arrays for regular and EV vehicles,
    along with occupancy counters for efficient capacity checks.

    Attributes:
        level_number (int): The floor/level number identifier.
        regular_capacity (int): Total number of regular parking slots.
        ev_capacity (int): Total number of EV parking slots.
        regular_slots (list): Array of regular slots (None=empty, Vehicle=occupied).
        ev_slots (list): Array of EV slots (None=empty, ElectricVehicle=occupied).
        regular_occupied (int): Count of currently occupied regular slots.
        ev_occupied (int): Count of currently occupied EV slots.
    """

    def __init__(self, level_number, regular_capacity, ev_capacity):
        """Initialize a parking level with the given capacities.

        Args:
            level_number (int): The floor/level number.
            regular_capacity (int): Number of regular parking slots.
            ev_capacity (int): Number of EV parking slots.
        """
        self.level_number = level_number
        self.regular_capacity = regular_capacity
        self.ev_capacity = ev_capacity
        self.regular_slots = [EMPTY_SLOT] * regular_capacity
        self.ev_slots = [EMPTY_SLOT] * ev_capacity
        self.regular_occupied = 0
        self.ev_occupied = 0

    def is_full(self):
        """Check if all slots (both regular and EV) on this level are full.

        Returns:
            bool: True if no slots are available on this level.
        """
        return (self.regular_occupied >= self.regular_capacity
                and self.ev_occupied >= self.ev_capacity)

    def get_total_occupied(self):
        """Return total number of occupied slots on this level.

        Returns:
            int: Sum of occupied regular and EV slots.
        """
        return self.regular_occupied + self.ev_occupied

    def get_total_capacity(self):
        """Return total slot capacity of this level.

        Returns:
            int: Sum of regular and EV capacities.
        """
        return self.regular_capacity + self.ev_capacity


class ParkingLot:
    """Manages a multi-level parking facility.

    The ParkingLot coordinates operations across multiple ParkingLevel instances.
    It uses the Strategy pattern for parking/removal operations and the Factory
    Method pattern for vehicle creation.

    This class contains NO GUI or Tkinter references — it is purely business logic.

    Attributes:
        levels (dict): Mapping of level_number (int) → ParkingLevel instance.
        regular_strategy (RegularParkingStrategy): Strategy for regular vehicles.
        ev_strategy (EVParkingStrategy): Strategy for electric vehicles.
    """

    def __init__(self):
        """Initialize an empty parking lot with no levels."""
        self.levels = {}
        self.regular_strategy = RegularParkingStrategy()
        self.ev_strategy = EVParkingStrategy()

    def create_level(self, regular_capacity, ev_capacity, level_number):
        """Add a new parking level to the facility.

        Args:
            regular_capacity (int): Number of regular parking slots.
            ev_capacity (int): Number of EV parking slots.
            level_number (int): The floor/level number identifier.

        Returns:
            int: The level number that was created.

        Raises:
            ValueError: If a level with this number already exists.
        """
        if level_number in self.levels:
            raise ValueError(f"Level {level_number} already exists.")
        self.levels[level_number] = ParkingLevel(
            level_number, regular_capacity, ev_capacity
        )
        return level_number

    def _get_strategy(self, is_electric):
        """Return the appropriate parking strategy based on vehicle type.

        Args:
            is_electric (bool): True for electric vehicles, False for regular.

        Returns:
            ParkingStrategy: The selected strategy instance.
        """
        return self.ev_strategy if is_electric else self.regular_strategy

    def park(self, registration_number, make, model, color,
             is_electric, is_motorcycle):
        """Park a vehicle in the first available slot across all levels.

        Uses the Factory Method pattern to create the appropriate vehicle object,
        and the Strategy pattern to handle slot allocation.

        Args:
            registration_number (str): Vehicle registration number.
            make (str): Vehicle manufacturer.
            model (str): Vehicle model.
            color (str): Vehicle color.
            is_electric (bool): True if the vehicle is electric.
            is_motorcycle (bool): True if the vehicle is a motorcycle.

        Returns:
            tuple: (slot_number, level_number) on success, (-1, -1) if full.
        """
        # Factory Method: create the correct vehicle type
        factory = VehicleFactory.get_factory(is_electric, is_motorcycle)
        vehicle = factory.create_vehicle(
            registration_number, make, model, color
        )

        # Strategy Pattern: use appropriate parking strategy
        strategy = self._get_strategy(is_electric)

        # Search across all levels for an available slot
        for level_number in sorted(self.levels.keys()):
            level = self.levels[level_number]
            slot_number = strategy.park_vehicle(level, vehicle)
            if slot_number != -1:
                return slot_number, level_number

        return -1, -1

    def leave(self, slot_number, level_number, is_electric):
        """Remove a vehicle from a specific slot and level.

        Args:
            slot_number (int): The 1-based slot number.
            level_number (int): The level/floor number.
            is_electric (bool): True if removing from an EV slot.

        Returns:
            bool: True if vehicle was successfully removed, False otherwise.
        """
        if level_number not in self.levels:
            return False

        level = self.levels[level_number]
        strategy = self._get_strategy(is_electric)
        return strategy.remove_vehicle(level, slot_number)

    def get_status(self):
        """Get the current occupancy status of all levels.

        Returns:
            dict: {
                'regular': [(slot_num, level_num, vehicle), ...],
                'ev': [(slot_num, level_num, vehicle), ...]
            }
        """
        regular_vehicles = []
        ev_vehicles = []

        for level_number in sorted(self.levels.keys()):
            level = self.levels[level_number]

            for slot_index, vehicle in enumerate(level.regular_slots):
                if vehicle is not EMPTY_SLOT:
                    regular_vehicles.append(
                        (slot_index + 1, level_number, vehicle)
                    )

            for slot_index, vehicle in enumerate(level.ev_slots):
                if vehicle is not EMPTY_SLOT:
                    ev_vehicles.append(
                        (slot_index + 1, level_number, vehicle)
                    )

        return {'regular': regular_vehicles, 'ev': ev_vehicles}

    def get_charge_status(self):
        """Get charge levels for all parked electric vehicles.

        Returns:
            list: [(slot_num, level_num, reg_number, charge_pct), ...]
        """
        charge_data = []
        for level_number in sorted(self.levels.keys()):
            level = self.levels[level_number]
            for slot_index, vehicle in enumerate(level.ev_slots):
                if vehicle is not EMPTY_SLOT:
                    charge_data.append((
                        slot_index + 1,
                        level_number,
                        vehicle.registration_number,
                        vehicle.charge,
                    ))
        return charge_data

    def find_slot_by_registration(self, registration_number):
        """Find a vehicle's slot by its registration number.

        Searches both regular and EV slots across all levels.

        Args:
            registration_number (str): The registration number to search for.

        Returns:
            tuple: (slot_number, level_number, is_ev) if found.
            None: If vehicle not found.
        """
        for level_number in sorted(self.levels.keys()):
            level = self.levels[level_number]

            for slot_index, vehicle in enumerate(level.regular_slots):
                if (vehicle is not EMPTY_SLOT
                        and vehicle.registration_number == registration_number):
                    return (slot_index + 1, level_number, False)

            for slot_index, vehicle in enumerate(level.ev_slots):
                if (vehicle is not EMPTY_SLOT
                        and vehicle.registration_number == registration_number):
                    return (slot_index + 1, level_number, True)

        return None

    def find_slots_by_color(self, color):
        """Find all slots containing vehicles of a given color.

        Args:
            color (str): The color to search for.

        Returns:
            dict: {
                'regular': [(slot_num, level_num), ...],
                'ev': [(slot_num, level_num), ...]
            }
        """
        regular_results = []
        ev_results = []

        for level_number in sorted(self.levels.keys()):
            level = self.levels[level_number]

            for slot_index, vehicle in enumerate(level.regular_slots):
                if vehicle is not EMPTY_SLOT and vehicle.color == color:
                    regular_results.append((slot_index + 1, level_number))

            for slot_index, vehicle in enumerate(level.ev_slots):
                if vehicle is not EMPTY_SLOT and vehicle.color == color:
                    ev_results.append((slot_index + 1, level_number))

        return {'regular': regular_results, 'ev': ev_results}

    def find_registrations_by_color(self, color):
        """Find all registration numbers of vehicles with a given color.

        Args:
            color (str): The color to search for.

        Returns:
            dict: {'regular': [reg_num, ...], 'ev': [reg_num, ...]}
        """
        regular_regs = []
        ev_regs = []

        for level_number in sorted(self.levels.keys()):
            level = self.levels[level_number]

            for vehicle in level.regular_slots:
                if vehicle is not EMPTY_SLOT and vehicle.color == color:
                    regular_regs.append(vehicle.registration_number)

            for vehicle in level.ev_slots:
                if vehicle is not EMPTY_SLOT and vehicle.color == color:
                    ev_regs.append(vehicle.registration_number)

        return {'regular': regular_regs, 'ev': ev_regs}

    def get_level_numbers(self):
        """Return a sorted list of all level numbers in this facility.

        Returns:
            list: Sorted list of level number integers.
        """
        return sorted(self.levels.keys())
