# app.py

import tkinter as tk
from models import Robot, Package
from utils import a_star_pathfinding, update_robot_state

# --- Simulation Parameters ---
WAREHOUSE_WIDTH = 20
WAREHOUSE_HEIGHT = 15
CELL_SIZE = 30
PACKAGE_INTAKE = (0, 7)
SORTING_BINS = [(19, 2), (19, 7), (19, 12)]


class WarehouseApp:
    def __init__(self, master):
        # This is the constructor for our Tkinter application.
        self.master = master  # A reference to the main Tkinter window.
        master.title("Warehouse Sorting Simulation")  # Sets the window title.

        self.canvas = tk.Canvas(
            master,
            width=WAREHOUSE_WIDTH * CELL_SIZE,
            height=WAREHOUSE_HEIGHT * CELL_SIZE,
            bg="white",
        )
        # Creates the main drawing area (canvas) and sets its size and background color.
        self.canvas.pack(padx=10, pady=10)  # Arranges the canvas in the window.

        # Initializes the lists of packages and robots.
        self.packages = [
            Package(1, SORTING_BINS[0]),
            Package(2, SORTING_BINS[1]),
            Package(3, SORTING_BINS[2]),
            Package(4, SORTING_BINS[0]),
        ]
        self.robots = [
            Robot(101, (2, 7)),
            Robot(102, (2, 8)),
        ]

        # Calls methods to draw the static elements of the warehouse.
        self.draw_grid()
        self.draw_static_elements()

        # Starts the main simulation loop by scheduling the first step after a delay.
        self.master.after(500, self.simulation_step)

    def draw_grid(self):
        # This function draws all the grid lines on the canvas.
        for i in range(WAREHOUSE_WIDTH):
            self.canvas.create_line(
                i * CELL_SIZE,
                0,
                i * CELL_SIZE,
                WAREHOUSE_HEIGHT * CELL_SIZE,
                fill="#e0e0e0",
            )
        for i in range(WAREHOUSE_HEIGHT):
            self.canvas.create_line(
                0,
                i * CELL_SIZE,
                WAREHOUSE_WIDTH * CELL_SIZE,
                i * CELL_SIZE,
                fill="#e0e0e0",
            )

    def draw_static_elements(self):
        # This function draws the sorting bins and intake area.
        for i, bin_loc in enumerate(SORTING_BINS):
            x1, y1 = bin_loc[0] * CELL_SIZE, bin_loc[1] * CELL_SIZE
            x2, y2 = x1 + CELL_SIZE, y1 + CELL_SIZE
            self.canvas.create_rectangle(x1, y1, x2, y2, fill="green", tags=f"bin-{i}")
            self.canvas.create_text(
                x1 + CELL_SIZE / 2,
                y1 + CELL_SIZE / 2,
                text=f"Bin {i+1}",
                fill="white",
                font=("Arial", 8),
            )

        x1, y1 = PACKAGE_INTAKE[0] * CELL_SIZE, PACKAGE_INTAKE[1] * CELL_SIZE
        x2, y2 = x1 + CELL_SIZE, y1 + CELL_SIZE
        self.canvas.create_rectangle(x1, y1, x2, y2, fill="orange", tags="intake")
        self.canvas.create_text(
            x1 + CELL_SIZE / 2,
            y1 + CELL_SIZE / 2,
            text="Intake",
            fill="white",
            font=("Arial", 8),
        )

    def draw_dynamic_elements(self):
        # This function draws the robots and packages.
        self.canvas.delete(
            "dynamic"
        )  # Deletes all elements with the "dynamic" tag from the previous frame.

        for robot in self.robots:
            # Loop through all robots and draw their icon and ID tag on the canvas.
            x, y = robot.location
            x1, y1 = x * CELL_SIZE + CELL_SIZE / 4, y * CELL_SIZE + CELL_SIZE / 4
            x2, y2 = (
                x * CELL_SIZE + CELL_SIZE * 3 / 4,
                y * CELL_SIZE + CELL_SIZE * 3 / 4,
            )
            self.canvas.create_rectangle(
                x1, y1, x2, y2, fill="blue", tags=("dynamic", f"robot-{robot.robot_id}")
            )
            self.canvas.create_text(
                x * CELL_SIZE + CELL_SIZE / 2,
                y * CELL_SIZE + CELL_SIZE / 2,
                text=str(robot.robot_id),
                fill="white",
                font=("Arial", 8),
                tags="dynamic",
            )

        for pkg in self.packages:
            # Loop through all packages and draw their icon and ID tag.
            # The 'pkg.location is not None' check prevents the TypeError we saw earlier.
            if pkg.status != "sorted" and pkg.location is not None:
                x, y = pkg.location
                x1, y1 = x * CELL_SIZE, y * CELL_SIZE
                x2, y2 = x1 + CELL_SIZE, y1 + CELL_SIZE
                self.canvas.create_oval(
                    x1 + 5,
                    y1 + 5,
                    x2 - 5,
                    y2 - 5,
                    fill="red",
                    tags=("dynamic", f"package-{pkg.package_id}"),
                )
                self.canvas.create_text(
                    x * CELL_SIZE + CELL_SIZE / 2,
                    y * CELL_SIZE + CELL_SIZE / 2,
                    text=str(pkg.package_id),
                    fill="white",
                    font=("Arial", 8),
                    tags="dynamic",
                )

    def simulation_step(self):
        # This function is the core of our animation loop.

        # Update each robot's state by calling the logic from utils.py.
        for robot in self.robots:
            update_robot_state(
                robot,
                self.packages,
                PACKAGE_INTAKE,
                a_star_pathfinding,
                WAREHOUSE_WIDTH,
                WAREHOUSE_HEIGHT,
            )

        # Redraw the UI elements with their new positions.
        self.draw_dynamic_elements()

        # Check if the simulation is complete.
        if all(p.status == "sorted" for p in self.packages):
            print("✅ All packages sorted! Simulation complete.")
            return

        # Schedule the next step of the simulation after a 500ms delay.
        self.master.after(500, self.simulation_step)
