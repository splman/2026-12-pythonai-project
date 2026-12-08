Functional Requirements
Smok przy tworzeniu ma losowe punkty życia z zakresu 50 do 100

Use Case
Stwórz smoka o nazwie "Wawelski"

Stworzenie smoka bez nazwy podnosi błąd

Smok przy tworzeniu ma losowe punkty życia

Tests

Feature: Dragon health

Scenario: Create Dragon has random health points
    Given Dragon does not exist
     When Dragon is created with name "Wawelski"
     Then Dragon exists
      And Health is between 50 and 100