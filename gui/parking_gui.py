"""Parking GUI module - Tkinter-based user interface for the Parking Lot Manager.

This module contains all GUI-related code, completely separated from the
business logic in parking_lot.py. It follows the Single Responsibility
Principle by handling only user interaction, input validation, and display.

The GUI communicates with ParkingLot through clean method calls and receives
data back (not formatted strings), then handles all formatting and display.
"""

import tkinter as tk
from tkinter import messagebox
from parking.parking_lot import ParkingLot


class ParkingManagerGUI:
    """Tkinter GUI for the Parking Lot Manager application.

    This class manages all UI components, user input handling, and output
    display. It delegates all business logic to the ParkingLot instance.

    Attributes:
        root (tk.Tk): The root Tkinter window.
        parking_lot (ParkingLot): The business logic instance.
    """

    def __init__(self, root):
        """Initialize the GUI and build all widgets.

        Args:
            root (tk.Tk): The root Tkinter window.
        """
        self.root = root
        self.root.title("Parking Lot Manager")
        self.root.geometry("700x900")
        self.root.resizable(False, False)

        # Business logic instance — no GUI awareness
        self.parking_lot = ParkingLot()

        # Input variable declarations with descriptive names
        self.regular_spaces_input = tk.StringVar()
        self.ev_spaces_input = tk.StringVar()
        self.level_input = tk.StringVar()
        self.make_input = tk.StringVar()
        self.model_input = tk.StringVar()
        self.color_input = tk.StringVar()
        self.registration_input = tk.StringVar()
        self.is_electric_input = tk.IntVar()
        self.is_motorcycle_input = tk.IntVar()
        self.remove_slot_input = tk.StringVar()
        self.remove_level_input = tk.StringVar()
        self.is_ev_removal_input = tk.IntVar()
        self.search_reg_input = tk.StringVar()
        self.search_color_slot_input = tk.StringVar()
        self.search_color_reg_input = tk.StringVar()

        # Build all GUI sections
        self._build_header()
        self._build_lot_creation_section()
        self._build_car_management_section()
        self._build_car_removal_section()
        self._build_search_section()
        self._build_status_section()
        self._build_output_area()

    def _build_header(self):
        """Build the application title header."""
        header_label = tk.Label(
            self.root, text="Parking Lot Manager", font="Arial 14 bold"
        )
        header_label.grid(row=0, column=0, padx=10, columnspan=4)

    def _build_lot_creation_section(self):
        """Build the 'Lot Creation' section with capacity and level inputs."""
        section_label = tk.Label(
            self.root, text="Lot Creation", font="Arial 12 bold"
        )
        section_label.grid(row=1, column=0, padx=10, columnspan=4)

        # Regular spaces input
        tk.Label(self.root, text="Regular Spaces", font="Arial 12").grid(
            row=2, column=0, padx=5
        )
        tk.Entry(
            self.root, textvariable=self.regular_spaces_input,
            width=6, font="Arial 12"
        ).grid(row=2, column=1, padx=4, pady=2)

        # EV spaces input
        tk.Label(self.root, text="EV Spaces", font="Arial 12").grid(
            row=2, column=2, padx=5
        )
        tk.Entry(
            self.root, textvariable=self.ev_spaces_input,
            width=6, font="Arial 12"
        ).grid(row=2, column=3, padx=4, pady=4)

        # Floor level input
        tk.Label(self.root, text="Floor Level", font="Arial 12").grid(
            row=3, column=0, padx=5
        )
        level_entry = tk.Entry(
            self.root, textvariable=self.level_input,
            width=6, font="Arial 12"
        )
        level_entry.grid(row=3, column=1, padx=4, pady=4)
        level_entry.insert(tk.INSERT, "1")

        # Create button
        tk.Button(
            self.root, command=self._on_create_lot,
            text="Create Parking Level", font="Arial 12",
            bg="lightblue", fg="black", activebackground="teal",
            padx=5, pady=5
        ).grid(row=4, column=0, padx=4, pady=4)

    def _build_car_management_section(self):
        """Build the 'Car Management' section for parking vehicles."""
        section_label = tk.Label(
            self.root, text="Car Management", font="Arial 12 bold"
        )
        section_label.grid(row=5, column=0, padx=10, columnspan=4)

        # Make input
        tk.Label(self.root, text="Make", font="Arial 12").grid(
            row=6, column=0, padx=5
        )
        tk.Entry(
            self.root, textvariable=self.make_input,
            width=12, font="Arial 12"
        ).grid(row=6, column=1, padx=4, pady=4)

        # Model input
        tk.Label(self.root, text="Model", font="Arial 12").grid(
            row=6, column=2, padx=5
        )
        tk.Entry(
            self.root, textvariable=self.model_input,
            width=12, font="Arial 12"
        ).grid(row=6, column=3, padx=4, pady=4)

        # Color input
        tk.Label(self.root, text="Color", font="Arial 12").grid(
            row=7, column=0, padx=5
        )
        tk.Entry(
            self.root, textvariable=self.color_input,
            width=12, font="Arial 12"
        ).grid(row=7, column=1, padx=4, pady=4)

        # Registration number input
        tk.Label(self.root, text="Registration #", font="Arial 12").grid(
            row=7, column=2, padx=5
        )
        tk.Entry(
            self.root, textvariable=self.registration_input,
            width=12, font="Arial 12"
        ).grid(row=7, column=3, padx=4, pady=4)

        # Checkboxes for Electric and Motorcycle
        tk.Checkbutton(
            self.root, text="Electric", variable=self.is_electric_input,
            onvalue=1, offvalue=0, font="Arial 12"
        ).grid(column=0, row=8, padx=4, pady=4)

        tk.Checkbutton(
            self.root, text="Motorcycle", variable=self.is_motorcycle_input,
            onvalue=1, offvalue=0, font="Arial 12"
        ).grid(column=1, row=8, padx=4, pady=4)

        # Park button
        tk.Button(
            self.root, command=self._on_park_vehicle,
            text="Park Vehicle", font="Arial 11",
            bg="lightblue", fg="black", activebackground="teal",
            padx=5, pady=5
        ).grid(column=0, row=9, padx=4, pady=4)

    def _build_car_removal_section(self):
        """Build the vehicle removal section with slot, level, and EV inputs."""
        # Slot number input
        tk.Label(self.root, text="Slot #", font="Arial 12").grid(
            row=10, column=0, padx=5
        )
        tk.Entry(
            self.root, textvariable=self.remove_slot_input,
            width=12, font="Arial 12"
        ).grid(row=10, column=1, padx=4, pady=4)

        # Level number input for removal
        tk.Label(self.root, text="Level #", font="Arial 12").grid(
            row=10, column=2, padx=5
        )
        tk.Entry(
            self.root, textvariable=self.remove_level_input,
            width=6, font="Arial 12"
        ).grid(row=10, column=3, padx=4, pady=4)

        # EV removal checkbox
        tk.Checkbutton(
            self.root, text="Remove EV?", variable=self.is_ev_removal_input,
            onvalue=1, offvalue=0, font="Arial 12"
        ).grid(column=0, row=11, padx=4, pady=4)

        # Remove button
        tk.Button(
            self.root, command=self._on_remove_vehicle,
            text="Remove Vehicle", font="Arial 11",
            bg="lightblue", fg="black", activebackground="teal",
            padx=5, pady=5
        ).grid(column=1, row=11, padx=4, pady=4)

    def _build_search_section(self):
        """Build the search section for finding vehicles by reg # or color."""
        # Spacer
        tk.Label(self.root, text="").grid(row=12, column=0)

        # Search by Registration #
        tk.Button(
            self.root, command=self._on_search_by_registration,
            text="Get Slot by Registration #", font="Arial 11",
            bg="lightblue", fg="black", activebackground="teal",
            padx=5, pady=5
        ).grid(column=0, row=13, padx=4, pady=4)

        tk.Entry(
            self.root, textvariable=self.search_reg_input,
            width=12, font="Arial 12"
        ).grid(row=13, column=1, padx=4, pady=4)

        # Search slots by Color
        tk.Button(
            self.root, command=self._on_search_slot_by_color,
            text="Get Slot by Color", font="Arial 11",
            bg="lightblue", fg="black", activebackground="teal",
            padx=5, pady=5
        ).grid(column=2, row=13, padx=4, pady=4)

        tk.Entry(
            self.root, textvariable=self.search_color_slot_input,
            width=12, font="Arial 12"
        ).grid(row=13, column=3, padx=4, pady=4)

        # Search registration # by Color
        tk.Button(
            self.root, command=self._on_search_reg_by_color,
            text="Get Registration # by Color", font="Arial 11",
            bg="lightblue", fg="black", activebackground="teal",
            padx=5, pady=5
        ).grid(column=0, row=14, padx=4, pady=4)

        tk.Entry(
            self.root, textvariable=self.search_color_reg_input,
            width=12, font="Arial 12"
        ).grid(row=14, column=1, padx=4, pady=4)

    def _build_status_section(self):
        """Build the status buttons for viewing lot and charge status."""
        # EV Charge Status button
        tk.Button(
            self.root, command=self._on_charge_status,
            text="EV Charge Status", font="Arial 11",
            bg="lightblue", fg="black", activebackground="teal",
            padx=5, pady=5
        ).grid(column=2, row=14, padx=4, pady=4)

        # Current Lot Status button
        tk.Button(
            self.root, command=self._on_lot_status,
            text="Current Lot Status", font="Arial 11",
            bg="PaleGreen1", fg="black", activebackground="PaleGreen3",
            padx=5, pady=5
        ).grid(column=0, row=15, padx=4, pady=4)

    def _build_output_area(self):
        """Build the text output area for displaying results."""
        self.output_field = tk.Text(self.root, width=80, height=15)
        self.output_field.grid(
            column=0, row=16, padx=10, pady=10, columnspan=4
        )

    # ─── Input Validation Helpers ──────────────────────────────────────

    def _validate_integer(self, value, field_name):
        """Validate that a string input is a positive integer.

        Args:
            value (str): The input string to validate.
            field_name (str): Human-readable field name for error messages.

        Returns:
            int or None: The parsed integer, or None if validation failed.
        """
        try:
            result = int(value)
            if result < 0:
                messagebox.showerror(
                    "Invalid Input",
                    f"{field_name} must be a non-negative number."
                )
                return None
            return result
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                f"{field_name} must be a valid number."
            )
            return None

    def _validate_not_empty(self, value, field_name):
        """Validate that a string input is not empty.

        Args:
            value (str): The input string to validate.
            field_name (str): Human-readable field name for error messages.

        Returns:
            bool: True if the value is non-empty, False otherwise.
        """
        if not value.strip():
            messagebox.showerror(
                "Missing Input",
                f"{field_name} cannot be empty."
            )
            return False
        return True

    # ─── GUI Event Handlers (callbacks) ────────────────────────────────

    def _on_create_lot(self):
        """Handle the 'Create Parking Level' button click.

        Validates inputs and delegates to ParkingLot.create_level().
        """
        regular = self._validate_integer(
            self.regular_spaces_input.get(), "Regular Spaces"
        )
        ev = self._validate_integer(
            self.ev_spaces_input.get(), "EV Spaces"
        )
        level = self._validate_integer(
            self.level_input.get(), "Floor Level"
        )

        if regular is None or ev is None or level is None:
            return

        try:
            self.parking_lot.create_level(regular, ev, level)
            output = (
                f"Created parking level {level} with "
                f"{regular} regular slots and {ev} EV slots\n"
            )
            self.output_field.insert(tk.INSERT, output)
        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def _on_park_vehicle(self):
        """Handle the 'Park Vehicle' button click.

        Validates inputs, delegates to ParkingLot.park(), and displays result.
        """
        registration = self.registration_input.get()
        make = self.make_input.get()
        model = self.model_input.get()
        color = self.color_input.get()
        is_electric = bool(self.is_electric_input.get())
        is_motorcycle = bool(self.is_motorcycle_input.get())

        # Validate required fields
        for field_value, field_name in [
            (registration, "Registration #"),
            (make, "Make"),
            (model, "Model"),
            (color, "Color"),
        ]:
            if not self._validate_not_empty(field_value, field_name):
                return

        # Check that at least one level exists
        if not self.parking_lot.levels:
            messagebox.showerror(
                "No Parking Lot",
                "Please create a parking level first."
            )
            return

        slot_number, level_number = self.parking_lot.park(
            registration, make, model, color, is_electric, is_motorcycle
        )

        if slot_number == -1:
            self.output_field.insert(
                tk.INSERT, "Sorry, parking lot is full\n"
            )
        else:
            output = (
                f"Allocated slot {slot_number} on level {level_number}\n"
            )
            self.output_field.insert(tk.INSERT, output)

    def _on_remove_vehicle(self):
        """Handle the 'Remove Vehicle' button click.

        Validates inputs and delegates to ParkingLot.leave().
        """
        slot = self._validate_integer(
            self.remove_slot_input.get(), "Slot #"
        )
        level = self._validate_integer(
            self.remove_level_input.get(), "Level #"
        )

        if slot is None or level is None:
            return

        is_electric = bool(self.is_ev_removal_input.get())
        success = self.parking_lot.leave(slot, level, is_electric)

        if success:
            output = f"Slot {slot} on level {level} is now free\n"
            self.output_field.insert(tk.INSERT, output)
        else:
            output = (
                f"Unable to remove vehicle from slot {slot} "
                f"on level {level}\n"
            )
            self.output_field.insert(tk.INSERT, output)

    def _on_search_by_registration(self):
        """Handle the 'Get Slot by Registration #' button click."""
        reg_number = self.search_reg_input.get()
        if not self._validate_not_empty(reg_number, "Registration #"):
            return

        result = self.parking_lot.find_slot_by_registration(reg_number)

        if result is not None:
            slot_num, level_num, is_ev = result
            slot_type = "EV" if is_ev else "Regular"
            output = (
                f"Found: Slot {slot_num}, Level {level_num} "
                f"({slot_type})\n"
            )
        else:
            output = "Vehicle not found\n"

        self.output_field.insert(tk.INSERT, output)

    def _on_search_slot_by_color(self):
        """Handle the 'Get Slot by Color' button click."""
        color = self.search_color_slot_input.get()
        if not self._validate_not_empty(color, "Color"):
            return

        results = self.parking_lot.find_slots_by_color(color)

        # Format regular results
        if results['regular']:
            slots_str = ", ".join(
                f"Slot {s} (Lvl {l})" for s, l in results['regular']
            )
            self.output_field.insert(
                tk.INSERT, f"Regular slots: {slots_str}\n"
            )
        else:
            self.output_field.insert(
                tk.INSERT, "No regular vehicles with that color\n"
            )

        # Format EV results
        if results['ev']:
            slots_str = ", ".join(
                f"Slot {s} (Lvl {l})" for s, l in results['ev']
            )
            self.output_field.insert(
                tk.INSERT, f"EV slots: {slots_str}\n"
            )
        else:
            self.output_field.insert(
                tk.INSERT, "No EVs with that color\n"
            )

    def _on_search_reg_by_color(self):
        """Handle the 'Get Registration # by Color' button click."""
        color = self.search_color_reg_input.get()
        if not self._validate_not_empty(color, "Color"):
            return

        results = self.parking_lot.find_registrations_by_color(color)

        if results['regular']:
            regs_str = ", ".join(results['regular'])
            self.output_field.insert(
                tk.INSERT, f"Registration Numbers: {regs_str}\n"
            )
        else:
            self.output_field.insert(
                tk.INSERT, "No regular vehicles with that color\n"
            )

        if results['ev']:
            regs_str = ", ".join(results['ev'])
            self.output_field.insert(
                tk.INSERT, f"Registration Numbers (EV): {regs_str}\n"
            )
        else:
            self.output_field.insert(
                tk.INSERT, "No EVs with that color\n"
            )

    def _on_charge_status(self):
        """Handle the 'EV Charge Status' button click."""
        charge_data = self.parking_lot.get_charge_status()

        header = "EV Charge Levels\nSlot\tLevel\tReg No.\t\tCharge %\n"
        self.output_field.insert(tk.INSERT, header)

        if not charge_data:
            self.output_field.insert(tk.INSERT, "No EVs currently parked\n")
            return

        for slot_num, level_num, reg_number, charge in charge_data:
            line = (
                f"{slot_num}\t{level_num}\t{reg_number}\t\t{charge}\n"
            )
            self.output_field.insert(tk.INSERT, line)

    def _on_lot_status(self):
        """Handle the 'Current Lot Status' button click."""
        status = self.parking_lot.get_status()

        # Regular vehicles section
        header = (
            "Vehicles\nSlot\tLevel\tReg No.\t\tColor\t\tMake\t\tModel\n"
        )
        self.output_field.insert(tk.INSERT, header)

        if not status['regular']:
            self.output_field.insert(
                tk.INSERT, "No regular vehicles parked\n"
            )
        else:
            for slot_num, level_num, vehicle in status['regular']:
                line = (
                    f"{slot_num}\t{level_num}\t"
                    f"{vehicle.registration_number}\t\t"
                    f"{vehicle.color}\t\t"
                    f"{vehicle.make}\t\t"
                    f"{vehicle.model}\n"
                )
                self.output_field.insert(tk.INSERT, line)

        # EV vehicles section
        ev_header = (
            "\nElectric Vehicles\n"
            "Slot\tLevel\tReg No.\t\tColor\t\tMake\t\tModel\n"
        )
        self.output_field.insert(tk.INSERT, ev_header)

        if not status['ev']:
            self.output_field.insert(tk.INSERT, "No EVs parked\n")
        else:
            for slot_num, level_num, vehicle in status['ev']:
                line = (
                    f"{slot_num}\t{level_num}\t"
                    f"{vehicle.registration_number}\t\t"
                    f"{vehicle.color}\t\t"
                    f"{vehicle.make}\t\t"
                    f"{vehicle.model}\n"
                )
                self.output_field.insert(tk.INSERT, line)
