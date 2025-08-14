# lib.py
import pyautogui
import time
import subprocess
import os

proc = None  # Global variable to store the process


def start_simulation():
    """Starts the Tkinter simulation by running the main.py script."""
    global proc
    # The path to the main file is inside the 'src' directory.
    script_path = os.path.join("src", "main.py")
    proc = subprocess.Popen(["python", script_path])
    print("Simulation started.")
    time.sleep(2)  # Give the application time to start and draw the window.


def close_simulation():
    """Closes the simulation application."""
    global proc
    if proc:
        proc.terminate()
        print("Simulation closed.")


def get_robot_position(robot_id):
    """
    Finds a robot by its image and returns its on-screen coordinates.
    Includes a simple delay to allow the application to render.
    """
    robot_image_path = os.path.join("tests", f"robot_{robot_id}.png")

    # Add a short delay to ensure the robot is visible
    time.sleep(5)

    try:
        # We're using a slightly lower confidence to be more flexible.
        location = pyautogui.locateOnScreen(robot_image_path, confidence=0.6)
        if location:
            return (location.left, location.top)
        else:
            raise Exception(f"Robot {robot_id} not found on screen.")
    except Exception as e:
        raise Exception(f"Error finding robot {robot_id}: {e}")


def get_package_position(package_id):
    """
    Finds a package by its image and returns its on-screen coordinates.
    Includes a simple delay to allow the application to render.
    """
    package_image_path = os.path.join("tests", f"package_{package_id}.png")

    # Add a short delay to ensure the package is visible
    time.sleep(1)

    try:
        # We're using a slightly lower confidence to be more flexible.
        location = pyautogui.locateOnScreen(package_image_path, confidence=0.6)
        if location:
            return (location.left, location.top)
        else:
            raise Exception(f"Package {package_id} not found on screen.")
    except Exception as e:
        raise Exception(f"Error finding package {package_id}: {e}")
