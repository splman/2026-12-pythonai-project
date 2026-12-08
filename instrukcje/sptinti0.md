*1 Tworzysz grę, która będzie maiła obiekt smoka

2  
Smok przy tworzeniu ma nazwę
Stwórz smoka o nazwie "Wawelski"


3 scenatiusz testowy 

Scenario: Create Dragon with name
    Given Dragon does not exist
     When Dragon is created with name "Wawelski"
     Then Dragon exists
      And Name is "Wawelski"*

