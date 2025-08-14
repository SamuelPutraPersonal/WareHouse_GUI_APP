# utils.py

import math


# --- Pathfinding and Grid Logic ---
def a_star_pathfinding(grid, start, end, WAREHOUSE_WIDTH, WAREHOUSE_HEIGHT):
    # This function implements the A* pathfinding algorithm to find the shortest path.
    def heuristic(a, b):
        # This nested function calculates the Manhattan distance, which is an estimate of the
        # distance between two points. A* uses this to prioritize which cells to explore.
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    open_list = [
        (0 + heuristic(start, end), 0, start, None)
    ]  # A list of potential paths to explore. The first item is a tuple containing the F-score, G-score, current position, and parent position.
    closed_set = (
        set()
    )  # A set to keep track of the coordinates we have already checked.

    while open_list:
        # Loop until a path is found or the open list is empty.
        open_list.sort()  # Sort the list to get the path with the lowest F-score (most promising).
        f_score, g_score, current_pos, parent = open_list.pop(
            0
        )  # Get and remove the best path.

        if current_pos == end:
            # If we've reached the destination, retrace our steps to build the final path and return it.
            path = []
            while parent:
                path.append(current_pos)
                current_pos, parent = parent
            path.reverse()
            return path

        closed_set.add(
            current_pos
        )  # Add the current position to the closed set so we don't check it again.

        neighbors = [
            # Check all four possible neighbors (up, down, left, right).
            (current_pos[0], current_pos[1] + 1),
            (current_pos[0], current_pos[1] - 1),
            (current_pos[0] + 1, current_pos[1]),
            (current_pos[0] - 1, current_pos[1]),
        ]

        for neighbor in neighbors:
            # For each neighbor, check if it's valid and should be added to the open list.
            if not (
                0 <= neighbor[0] < WAREHOUSE_WIDTH
                and 0 <= neighbor[1] < WAREHOUSE_HEIGHT
            ):
                continue  # Skip if the neighbor is outside the grid.

            if neighbor in closed_set:
                continue  # Skip if the neighbor is in the closed set.

            new_g_score = (
                g_score + 1
            )  # The new G-score is one step more than the current path.

            in_open = False
            for i, item in enumerate(open_list):
                _, g, pos, _ = item
                if pos == neighbor:
                    in_open = True
                    if new_g_score < g:
                        # If a better path to the neighbor is found, update its info in the open list.
                        open_list[i] = (
                            new_g_score + heuristic(neighbor, end),
                            new_g_score,
                            neighbor,
                            (current_pos, parent),
                        )
                    break

            if not in_open:
                # If the neighbor is not in the open list, add it with the new path info.
                open_list.append(
                    (
                        new_g_score + heuristic(neighbor, end),
                        new_g_score,
                        neighbor,
                        (current_pos, parent),
                    )
                )

    return []  # Return an empty list if no path is found.


def update_robot_state(
    robot,
    packages,
    PACKAGE_INTAKE,
    a_star_pathfinding_func,
    WAREHOUSE_WIDTH,
    WAREHOUSE_HEIGHT,
):
    # This function is the state machine for each robot. It determines what a robot should do next.
    if robot.status == "idle":
        # If the robot is idle, it looks for an unassigned package.
        for p in packages:
            if p.status == "unassigned":
                # If found, it assigns the package to itself, updates its status, and calculates a path to the intake.
                p.status = "assigned"
                p.location = PACKAGE_INTAKE
                robot.current_task = p
                robot.status = "moving_to_pickup"
                robot.path = a_star_pathfinding_func(
                    [],
                    robot.location,
                    PACKAGE_INTAKE,
                    WAREHOUSE_WIDTH,
                    WAREHOUSE_HEIGHT,
                )
                print(f"🤖 Robot {robot.robot_id} assigned to Package {p.package_id}.")
                break

    if robot.status == "moving_to_pickup":
        if not robot.path:
            # When the path is empty, it means the robot has arrived.
            print(f"🤖 Robot {robot.robot_id} arrived at pickup location.")
            robot.current_task.location = robot.location
            robot.status = "moving_to_sort"  # Change status and calculate a new path to the sorting bin.
            robot.path = a_star_pathfinding_func(
                [],
                robot.location,
                robot.current_task.destination,
                WAREHOUSE_WIDTH,
                WAREHOUSE_HEIGHT,
            )
        else:
            # If the path is not empty, move the robot to the next position in the path.
            robot.location = robot.path.pop(0)

    elif robot.status == "moving_to_sort":
        if not robot.path:
            # Arrived at the sorting bin.
            print(
                f"📦 Robot {robot.robot_id} sorted Package {robot.current_task.package_id}."
            )
            robot.current_task.location = robot.location
            robot.current_task.status = "sorted"  # Mark the package as sorted.
            robot.current_task = None
            robot.status = "idle"  # Return to an idle state.
        else:
            # Move the robot and its package to the next position.
            robot.location = robot.path.pop(0)
            robot.current_task.location = robot.location
