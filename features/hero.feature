Feature: Hero Alice

  Scenario: Hero requires a name
    When Hero is created without a name
    Then Hero creation fails with "Hero name is required"

  Scenario: Hero defaults
    Given Hero is created with name "Alice"
    Then Hero class is "Warrior"
    And Hero position is "(0, 0, 0)"

  Scenario: Hero moves
    Given Hero is created with name "Alice"
    When Hero is moved to 10, 20
    And Hero moves left 10 and down 20
    Then Hero position is "(0, 40, 0)"

  Scenario: Hero dies and drops gold
    Given Hero is created with name "Alice"
    And Hero carries 40 gold
    When Hero takes 1000 damage
    Then Hero texture is "img/alice/dead.png"
    And Hero dropped 40 gold at "(0, 0, 0)"

  Scenario: Battle ends with one winner
    Given Hero is created with name "Alice"
    And Dragon is created with name "Wawelski"
    When Hero fights the Dragon
    Then exactly one of them is dead
