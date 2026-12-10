Feature: Dragon health

  Scenario: Create Dragon has random health points
    Given Dragon does not exist
    When Dragon is created with name "Wawelski"
    Then Dragon exists
    And Health is between 50 and 100

  Scenario: Dragon can take damage
    Given Dragon is created with name "Wawelski"
     And Health is 3
     When Takes damage 2
     Then Health is 1

  Scenario: Dragon is dead when health is zero
    Given Dragon is created with name "Wawelski"
     When Health is 0
     Then Is dead

  Scenario: Dragon dies and display message
    Given Dragon is created with name "Wawelski"
     When Health is 0
     Then Text "Dragon Wawelski is dead" is displayed

  Scenario: Dragon dies and display gold
    Given Dragon is created with name "Wawelski"
     When Health is 0
     Then Text "AMOUNT gold dropped" is displayed

  Scenario: Dragon is dead when health is negative
    Given Dragon is created with name "Wawelski"
     When Health is -1
     Then Is dead
