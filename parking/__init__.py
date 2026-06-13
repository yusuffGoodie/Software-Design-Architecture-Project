"""Parking package - Contains business logic and the Strategy pattern.

Modules:
    parking_lot: ParkingLot and ParkingLevel classes (core business logic).
    parking_strategy: Strategy pattern for regular vs EV slot management.
"""

from parking.parking_lot import ParkingLot, ParkingLevel
from parking.parking_strategy import (
    ParkingStrategy,
    RegularParkingStrategy,
    EVParkingStrategy,
    EMPTY_SLOT,
)
