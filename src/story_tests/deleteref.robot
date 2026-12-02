*** Settings ***
Resource    resource.robot
Suite Setup    Open And Configure Browser
Suite Teardown    Close Browser

*** Test Cases ***

Can Edit Article Reference
    Go To    ${HOME_URL}/reset_db
    Go To    ${ADDREFERENCE_URL}
    Click    text=Artikkeli
    Get Title    ==    article
    Fill Text    input[name="author"]    Pekka Mäkelä
    Fill Text    input[name="title"]    Talvi
    Fill Text    input[name="journal"]    Helsingin sanomat
    Fill Text    input[name="year"]    2026
    Fill Text    input[name="volume"]    42
    Fill Text    input[name="number"]    000
    Fill Text    input[name="pages"]    5-55
    Click    button >> text=Lisää viite
    Get Title    ==    references
    Get Text    body    *=    Talvi
    Check Checkbox    input[name="remove"][value="article:1"]
    Click    text=Poista valitut
    Get Text    body    *=    Poistetaanko seuraavat lähdetietueet?
    Get Text    body    *=    Pekka Mäkelä - Talvi
    Click    button >> text=Poista
    Get Title    ==    references
    Get Text    body    *=    Viitteitä ei ole vielä lisätty.
    

Can Cancel Editing Article Reference
    Go To    ${HOME_URL}/reset_db
    Go To    ${ADDREFERENCE_URL}
    Click    text=Artikkeli
    Get Title    ==    article
    Fill Text    input[name="author"]    Maria Mäkinen
    Fill Text    input[name="title"]    Kesä
    Fill Text    input[name="journal"]    Helsingin Sanoamt
    Fill Text    input[name="year"]    2025
    Fill Text    input[name="volume"]    40
    Fill Text    input[name="number"]    001
    Fill Text    input[name="pages"]    5-56
    Click    button >> text=Lisää viite
    Get Title    ==    references
    Check Checkbox    input[name="remove"][value="article:1"]
    Click    text=Poista valitut
    Get Text    body    *=    Poistetaanko seuraavat lähdetietueet?
    Get Text    body    *=    Maria Mäkinen - Kesä
    Click    text=Peruuta
    Get Title    ==    references
    Get Text    body    *=    Kesä
    