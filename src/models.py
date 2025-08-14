# models.py


# --- Core Data Models ---
class Package:
    def __init__(self, id, destination):
        # This is the constructor. It runs whenever a new Package object is created.
        self.package_id = id  # A unique number to identify the package.
        self.destination = destination  # The (x, y) coordinates of its sorting bin.
        self.status = "unassigned"  # The current state of the package: unassigned, assigned, or sorted.
        self.location = None  # The package's current (x, y) coordinates. It starts as None because it hasn't been placed yet.


class Robot:
    def __init__(self, id, start_location):
        # This is the constructor for the Robot object.
        self.robot_id = id  # A unique number to identify the robot.
        self.location = start_location  # The robot's starting (x, y) coordinates.
        self.status = "idle"  # The robot's current state: idle, moving_to_pickup, or moving_to_sort.
        self.current_task = (
            None  # A reference to the Package object it is currently handling.
        )
        self.path = []  # A list of (x, y) coordinates to follow to its destination.
