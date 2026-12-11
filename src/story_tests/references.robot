
*** Settings ***
Resource    resource.robot
Suite Setup    Open And Configure Browser
Suite Teardown    Close Browser

*** Test Cases ***

# Hyväksymisehdot:
# Hyväksymisehdot:
# 1. Käyttäjä voi avata yksittäisen viitteen omalle sivulleen.
# 2. Viitteen omalla sivulla näytetään viitteen otsikko.
# 3. Viitteen omalla sivulla näytetään viitteen tyyppi.
# 4. Viitteen omalla sivulla näytetään kaikki viitteen tallennetut tiedot.
# 5. Käyttäjä voi palata takaisin viitelistaukseen.


Can Check Reference on Its Own Page
    Go To    ${HOME_URL}/reset_db
    Go To    ${ADDREFERENCE_URL}
    Click    text=Artikkeli
    Get Title    ==    article
    Fill Text    input[name="author"]    Pekka Mäkelä
    Fill Text    input[name="title"]    Talvi
    Fill Text    input[name="journal"]    Helsingin sanomat
    Fill Text    input[name="year"]    2026
    Fill Text    input[name="volume"]    42
    Fill Text    input[name="pages"]    5-55
    Click    button >> text=Lisää viite
    Get Title    ==    references
    Click    text=Talvi
    Get Text    body    *=    Viitteen kaikki tiedot:
    Get Text    body    *=    article
    Get Text    body    *=    Pekka Mäkelä
    Get Text    body    *=    Talvi
    Get Text    body    *=    Helsingin sanomat
    Get Text    body    *=    2026
    Get Text    body    *=    42
    Get Text    body    *=    5-55
    Click    text=Takaisin viitelistaukseen
    Get Title    ==    references
    


