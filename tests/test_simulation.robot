*** Settings ***
Documentation     A test suite to verify robot and package movement in the simulation.
Resource          keywords.resource
Library           OperatingSystem
Library           Process

*** Test Cases ***
Robot Should Move from Start Position
    [Documentation]    Verifies that a robot moves from its starting position after the simulation begins.
    Given the simulation has started
    And the application has loaded
    When the simulation progresses for a period
    Then robot 101's position should be different from its starting position    101
    And the simulation should be closed

Robot Should Move a Package
    [Documentation]    Verifies that a robot successfully picks up and moves a package.
    Given the simulation has started
    And the application has loaded
    And robot 101's initial position is stored    101
    And package 1's initial position is stored    1
    When the simulation progresses for a period
    Then robot 101's final position should not be its initial position    101
    And package 1's final position should not be its initial position    1
    #And the positions of robot 101 and package 1 should be the same    101    1
    And the simulation should be closed

Application Can Be Started and Closed
    [Documentation]    A basic test to verify the setup and teardown process.
    Given the simulation has started
    And the application has loaded
    When the simulation is closed
    Then the simulation process should be terminated
