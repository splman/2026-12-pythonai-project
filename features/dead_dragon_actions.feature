Feature: Dead dragon actions

  Scenario: Dead dragon cannot deal damage
    Given Dragon is created with name "Wawelski"
      And Dragon has 0 health
     When Makes damage
     Then Result is 0

  Scenario: Dead dragon cannot take damage
    Given Dragon is created with name "Wawelski"
      And Dragon has 0 health
     When Dragon takes 10 damage
     Then Dragon health is 0

  Scenario: Dead dragon cannot move
    Given Dragon is created with name "Wawelski"
      And Dragon has 0 health
     When Dragon moves right by 10
     Then Dragon position is unchanged
