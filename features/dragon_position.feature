Feature: Dragon position

  Scenario: Position stores its initial coordinates
    Given Position is created with x=3 y=4
    Then Position coordinates are x=3 y=4

  Scenario: Dragon can be set at any position
    Given Dragon is created with name "Wawelski"
     When Sets position x=1 y=2
     Then Position x is 1
      And Position y is 2

  Scenario: Create Dragon with default position
    Given Dragon does not exist
    When Dragon is created with name "Wawelski"
    Then Dragon exists
    And Position x is 0
    And Position y is 0

  Scenario: Create Dragon with initial position
    Given Dragon does not exist
    When Dragon is created with name "Wawelski" and position x=50 y=100
    Then Dragon exists
    And Position x is 50
    And Position y is 100

  Scenario: Dragon returns its position
    Given Dragon is created with name "Wawelski"
      And Position x is 1
      And Position y is 2
     When Gets position
     Then Result is exactly "(1, 2)"

  Scenario: Dragon and position object share coordinates
    Given Dragon is created with name "Wawelski"
     When The position object's coordinates are x=3 y=4
     Then Position x is 3
      And Position y is 4
     When Gets position
     Then Result is exactly "(3, 4)"

  Scenario: Dragon moves right
    Given Dragon is created with name "Wawelski"
      And Position x is 10
      And Position y is 20
     When Changes position right by 1
     Then Position x is 11
      And Position y is 20

  Scenario: Dragon moves left
    Given Dragon is created with name "Wawelski"
      And Position x is 10
      And Position y is 20
     When Changes position left by 1
     Then Position x is 9
      And Position y is 20

  Scenario: Dragon moves down
    Given Dragon is created with name "Wawelski"
      And Position x is 10
      And Position y is 20
     When Changes position down by 1
     Then Position x is 10
      And Position y is 21

  Scenario: Dragon moves up
    Given Dragon is created with name "Wawelski"
      And Position x is 10
      And Position y is 20
     When Changes position up by 1
     Then Position x is 10
      And Position y is 19

  Scenario: Dragon moves horizontal
    Given Dragon is created with name "Wawelski"
      And Position x is 10
      And Position y is 20
     When Changes position right by 1
      And Changes position left by 2
     Then Position x is 9
      And Position y is 20

  Scenario: Dragon moves vertical
    Given Dragon is created with name "Wawelski"
      And Position x is 10
      And Position y is 20
     When Changes position down by 1
      And Changes position up by 2
     Then Position x is 10
      And Position y is 19

  Scenario: Dragon moves omnidirectional
    Given Dragon is created with name "Wawelski"
      And Position x is 10
      And Position y is 20
     When Changes position right by 1
      And Changes position left by 2
      And Changes position down by 3
      And Changes position up by 4
     Then Position x is 9
      And Position y is 19
