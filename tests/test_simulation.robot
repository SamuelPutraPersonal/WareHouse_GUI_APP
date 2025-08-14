*** Settings ***
Library    tests/lib.py
Library    OperatingSystem
Library    Process

*** Test Cases ***
Verify Robot Movement
    [Documentation]    Starts the simulation and verifies that a robot moves from its starting position.
    
    Start Simulation
    Sleep    1s    # Add a 1-second pause to ensure the app is ready.
    
    Log To Console    \n--- Verifying Initial State ---
    
    ${initial_robot_x}=    Get Robot Position    101
    Log To Console    Robot 101 initial position: ${initial_robot_x}
    
    ${initial_package_x}=    Get Package Position    1
    Log To Console    Package 1 initial position: ${initial_package_x}
    
    Log To Console    \n--- Waiting 5 seconds for the simulation to progress... ---
    Sleep    5s
    
    Log To Console    \n--- Verifying Final State ---
    
    ${final_robot_x}=    Get Robot Position    101
    Log To Console    Robot 101 final position: ${final_robot_x}
    
    Should Not Be Equal    ${initial_robot_x}    ${final_robot_x}    Robot did not move.
    
    Sleep    1s
    ${final_package_x}=    Get Package Position    1
    Log To Console    Package 1 final position: ${final_package_x}
    Should Not Be Equal    ${initial_package_x}    ${final_package_x}    Package did not move.

    Close Simulation
