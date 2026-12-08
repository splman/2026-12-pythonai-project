wymagana funcjonalność
Smok przy tworzeniu podnosi błąd jeżeli nie ma nazwy

2 Use Case
Stwórz smoka o nazwie "Wawelski"
Stworzenie smoka bez nazwy podnosi błąd

3 Scenariusz testowy

Feature: Dragon create

Scenario: Create Dragon without name (raise an error)
    Given Dragon does not exist
     When Dragon is created without name
     Then Raise an error with message