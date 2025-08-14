# main.py

import tkinter as tk
from app import WarehouseApp

if __name__ == "__main__":
    # This block ensures the code inside only runs when this file is executed directly.
    # It prevents the code from running if the file is imported into another script.
    root = tk.Tk()  # Creates the main window for the application.
    app = WarehouseApp(
        root
    )  # Creates an instance of our WarehouseApp, which sets up the entire UI and logic.
    root.mainloop()  # Starts the Tkinter event loop, which listens for user input and handles all GUI events.
