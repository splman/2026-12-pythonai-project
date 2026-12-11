1 Functional Requirements
Smok w trakcie gry może zadawać losowe obrażenia z przedziału od 5 do 20

2. Use Case
Stwórz smoka o nazwie "Wawelski"

Stworzenie smoka bez nazwy podnosi błąd

Smok przy tworzeniu ma losowe punkty życia

Ustaw inicjalną pozycję smoka na x=50, y=100

Pobierz aktualną pozycję

Ustaw nową pozycję smoka na x=10, y=20

Przesuń smoka w lewo o 10 i w dół o 20

Przesuń smoka w lewo o 10 i w prawo o 15

Przesuń smoka w prawo o 15 i w górę o 5

Przesuń smoka w dół o 5

Smok zadaje obrażenia (losowo 5-20)

3. tests
Feature: Dragon damage

Scenario: Dragon can make random damage between 5 and 20
    Given Dragon is created with name "Wawelski"
     When Makes damage
     Then Result is between 5 and 20