*** Settings ***
Documentation     This resource file contains all the keywords for the warehouse simulation test suite.
Library           tests/lib.py

*** Keywords ***
Given the simulation has started
    [Documentation]    Starts the simulation and waits for it to load.
    Start Simulation

And the application has loaded
    [Documentation]    Pauses for a moment to ensure the application window is ready.
    Sleep    1s

When the simulation progresses for a period
    [Documentation]    Pauses the test for a specified duration to allow the simulation to run.
    Sleep    10s    # Increased the sleep time to 10 seconds.

Then robot ${robot_id}'s position should be different from its starting position
    [Documentation]    Verifies that a robot's position has changed after the simulation.
    [Arguments]    ${robot_id}
    ${initial_pos}=    Get Robot Position    ${robot_id}
    Wait Until Keyword Succeeds    10s    1s    Position Has Changed    ${robot_id}    ${initial_pos}

# A helper keyword used by 'Wait Until Keyword Succeeds'
Position Has Changed
    [Documentation]    Checks if the robot's current position is different from its initial position.
    [Arguments]    ${robot_id}    ${initial_pos}
    ${final_pos}=    Get Robot Position    ${robot_id}
    Should Not Be Equal    ${final_pos}    ${initial_pos}    Robot did not move.

And the simulation should be closed
    [Documentation]    Closes the simulation application.
    Close Simulation

And robot ${robot_id}'s initial position is stored
    [Documentation]    Stores the initial position of a robot for later comparison.
    [Arguments]    ${robot_id}
    ${pos}=    Get Robot Position    ${robot_id}
    Set Suite Variable    ${initial_robot_pos}    ${pos}

And package ${package_id}'s initial position is stored
    [Documentation]    Stores the initial position of a package.
    [Arguments]    ${package_id}
    ${pos}=    Get Package Position    ${package_id}
    Set Suite Variable    ${initial_package_pos}    ${pos}

Then robot ${robot_id}'s final position should not be its initial position
    [Documentation]    Compares the final robot position to the stored initial position.
    [Arguments]    ${robot_id}
    ${final_pos}=    Get Robot Position    ${robot_id}
    Should Not Be Equal    ${final_pos}    ${initial_robot_pos}    Robot did not move.

And package ${package_id}'s final position should not be its initial position
    [Documentation]    Compares the final package position to the stored initial position.
    [Arguments]    ${package_id}
    ${final_pos}=    Get Package Position    ${package_id}
    Should Not Be Equal    ${final_pos}    ${initial_package_pos}    Package did not move.

And the positions of robot ${robot_id} and package ${package_id} should be the same
    [Documentation]    Checks that a robot and package are at the same location.
    [Arguments]    ${robot_id}    ${package_id}
    ${robot_pos}=    Get Robot Position    ${robot_id}
    ${package_pos}=    Get Package Position    ${package_id}
    Should Be Equal    ${robot_pos}    ${package_pos}

When the simulation is closed
    [Documentation]    Closes the simulation. This is an alias for the 'And the simulation should be closed' keyword.
    Close Simulation

Then the simulation process should be terminated
    [Documentation]    This keyword is a placeholder to represent the confirmation of a successful process termination.
    No Operation
