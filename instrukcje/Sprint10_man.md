##Functional Requirements
Smok w trakcie gry ginie, gdy punkty życia spadną do lub poniżej zera

##2. Use Case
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

Zadaj 10 obrażeń smokowi

Zadaj 20 obrażeń smokowi

Zadaj 30 obrażeń smokowi

Zadaj 40 obrażeń smokowi

Zadaj 50 obrażeń smokowi

3. Tests
Dragon health

Scenario: Dragon is dead when health is zero
    Given Dragon is created with name "Wawelski"
     When Health is 0
     Then Is dead

Scenario: Dragon is dead when health is negative
    Given Dragon is created with name "Wawelski"
     When Health is -1
     Then Is dead