"""ParkingManager - Entry point for the Parking Lot Manager application.

This is the main entry point that creates the Tkinter root window and
launches the ParkingManagerGUI. All business logic is in parking/parking_lot.py,
all GUI code is in gui/parking_gui.py, and all models are in models/.

Usage:
    python3 ParkingManager.py
"""

import tkinter as tk
from gui.parking_gui import ParkingManagerGUI


def main():
    """Initialize the Tkinter root window and start the application."""
    root = tk.Tk()
    ParkingManagerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
