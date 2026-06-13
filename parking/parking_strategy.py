"""Parking Strategy module - Implements the Strategy design pattern.

The Strategy pattern encapsulates the different parking algorithms for
regular vehicles and electric vehicles into interchangeable strategy objects.
This eliminates the nested if-else chains that previously existed in the
ParkingLot.park() and ParkingLot.leave() methods, and also eliminates the
massive code duplication where every search method had a regular and EV variant
(e.g., getSlotNumFromColor + getSlotNumFromColorEv).

Pattern: Strategy (Behavioral - Gang of Four)

Structure:
    ParkingStrategy (Abstract Strategy / Interface)
    ├── RegularParkingStrategy  → operates on regular_slots
    └── EVParkingStrategy       → operates on ev_slots

Usage Example:
    strategy = EVParkingStrategy()
    slot_number = strategy.park_vehicle(level, vehicle)
    success = strategy.remove_vehicle(level, slot_number)

Why Strategy over simple if-else:
    1. Each strategy is independently testable
    2. New parking categories (VIP, Handicap) just add new Strategy subclasses
    3. ParkingLot code stays clean — it delegates to the strategy without
       knowing the internal details of slot management
"""

from abc import ABC, abstractmethod


# Named constant replacing the magic value -1 used for empty slots.
# Using None is more Pythonic and avoids confusion with valid integer values.
EMPTY_SLOT = None


class ParkingStrategy(ABC):
    """Abstract strategy defining the interface for parking operations.

    Each concrete strategy manages a specific category of parking slots
    (regular or EV) on a ParkingLevel.
    """

    @abstractmethod
    def find_available_slot(self, level):
        """Find the first available slot on a given parking level.

        Args:
            level (ParkingLevel): The parking level to search.

        Returns:
            int or None: The 0-based index of the first empty slot,
                         or None if all slots are occupied.
        """
        pass

    @abstractmethod
    def park_vehicle(self, level, vehicle):
        """Park a vehicle on the given level using this strategy's slot type.

        Args:
            level (ParkingLevel): The parking level to park on.
            vehicle (Vehicle): The vehicle to park.

        Returns:
            int: The 1-based slot number assigned, or -1 if no slot available.
        """
        pass

    @abstractmethod
    def remove_vehicle(self, level, slot_number):
        """Remove a vehicle from the specified slot on the level.

        Args:
            level (ParkingLevel): The parking level.
            slot_number (int): The 1-based slot number to vacate.

        Returns:
            bool: True if vehicle was successfully removed, False otherwise.
        """
        pass

    @abstractmethod
    def get_occupied_count(self, level):
        """Return the number of occupied slots managed by this strategy.

        Args:
            level (ParkingLevel): The parking level.

        Returns:
            int: Number of currently occupied slots.
        """
        pass

    @abstractmethod
    def get_capacity(self, level):
        """Return the total slot capacity managed by this strategy.

        Args:
            level (ParkingLevel): The parking level.

        Returns:
            int: Total number of slots.
        """
        pass

    @abstractmethod
    def get_slots(self, level):
        """Return the slot list managed by this strategy.

        Args:
            level (ParkingLevel): The parking level.

        Returns:
            list: The list of slots (each is either EMPTY_SLOT or a Vehicle).
        """
        pass


class RegularParkingStrategy(ParkingStrategy):
    """Strategy for managing regular (non-electric) vehicle parking slots."""

    def find_available_slot(self, level):
        """Search regular slots for the first available position."""
        for index, slot in enumerate(level.regular_slots):
            if slot is EMPTY_SLOT:
                return index
        return None

    def park_vehicle(self, level, vehicle):
        """Park a regular vehicle in the first available regular slot."""
        if level.regular_occupied >= level.regular_capacity:
            return -1

        slot_index = self.find_available_slot(level)
        if slot_index is None:
            return -1

        level.regular_slots[slot_index] = vehicle
        level.regular_occupied += 1
        return slot_index + 1  # Return 1-based slot number

    def remove_vehicle(self, level, slot_number):
        """Remove a vehicle from the specified regular slot."""
        slot_index = slot_number - 1  # Convert 1-based to 0-based index
        if (0 <= slot_index < level.regular_capacity
                and level.regular_slots[slot_index] is not EMPTY_SLOT):
            level.regular_slots[slot_index] = EMPTY_SLOT
            level.regular_occupied -= 1
            return True
        return False

    def get_occupied_count(self, level):
        return level.regular_occupied

    def get_capacity(self, level):
        return level.regular_capacity

    def get_slots(self, level):
        return level.regular_slots


class EVParkingStrategy(ParkingStrategy):
    """Strategy for managing electric vehicle parking slots."""

    def find_available_slot(self, level):
        """Search EV slots for the first available position."""
        for index, slot in enumerate(level.ev_slots):
            if slot is EMPTY_SLOT:
                return index
        return None

    def park_vehicle(self, level, vehicle):
        """Park an EV in the first available EV-designated slot."""
        if level.ev_occupied >= level.ev_capacity:
            return -1

        slot_index = self.find_available_slot(level)
        if slot_index is None:
            return -1

        level.ev_slots[slot_index] = vehicle
        level.ev_occupied += 1
        return slot_index + 1  # Return 1-based slot number

    def remove_vehicle(self, level, slot_number):
        """Remove a vehicle from the specified EV slot."""
        slot_index = slot_number - 1  # Convert 1-based to 0-based index
        if (0 <= slot_index < level.ev_capacity
                and level.ev_slots[slot_index] is not EMPTY_SLOT):
            level.ev_slots[slot_index] = EMPTY_SLOT
            level.ev_occupied -= 1
            return True
        return False

    def get_occupied_count(self, level):
        return level.ev_occupied

    def get_capacity(self, level):
        return level.ev_capacity

    def get_slots(self, level):
        return level.ev_slots
