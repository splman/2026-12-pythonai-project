1 Functional Requirements
-Smok przy tworzeniu zajmuje domyślną pozycję x=0 y=0

- Smok przy tworzeniu może mieć ustawioną dowolną pozycję

2 Non-Functional Requirements
Górny lewy róg ekranu to punkt x=0 y=0

3  Use Case
Stwórz smoka o nazwie "Wawelski"

Stworzenie smoka bez nazwy podnosi błąd

Smok przy tworzeniu ma losowe punkty życia

Ustaw inicjalną pozycję smoka na x=50, y=100

4 Tests

Dragon position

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