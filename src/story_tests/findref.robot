
*** Settings ***
Resource    resource.robot
Suite Setup    Open And Configure Browser
Suite Teardown    Close Browser

*** Test Cases ***

# Hyväksymisehdot:
# 1. Käyttäjä voi hakea viitteitä hakukentän avulla.
# 2. Hakutuloksissa näytetään hakua vastaava viite.
# 3. Hakutuloksissa näytetään viitteen tiedot.

Can Search References Successfully
    Go To    ${HOME_URL}/reset_db
    Go To    ${ADDREFERENCE_URL}
    Click    text=Artikkeli
    Fill Text    input[name="author"]    Pekka Mäkelä
    Fill Text    input[name="title"]    Talvi
    Fill Text    input[name="journal"]    Helsingin sanomat
    Fill Text    input[name="year"]    2026
    Fill Text    input[name="volume"]    42
    Fill Text    input[name="pages"]    5-55
    Click    button >> text=Lisää viite
    Get Title    ==    references
    Fill Text    input[name="query"]    Talvi
    Click    button >> text=Hae
    Get Text    body    *=    Hakutulokset haulle "Talvi"
    Get Text    body    *=    Talvi
    Get Text    body    *=    Pekka Mäkelä
    Get Text    body    *=    Helsingin sanomat

# Hyväksymisehdot:
# 1. Käyttäjä voi hakea viitteitä hakukentän avulla.
# 2. Jos vastaavaa viitettä ei löydy, hakutuloksia ei näytetä.
# 3. Käyttäjälle ilmoitetaan, ettei viitteitä ole lisätty.

Can Search References With No Results
    Go To    ${HOME_URL}/reset_db
    Go To    ${ADDREFERENCE_URL}
    Click    text=Artikkeli
    Fill Text    input[name="author"]    Simo Korhonen
    Fill Text    input[name="title"]    Logiikka
    Fill Text    input[name="journal"]    Pohjoinen Tiede
    Fill Text    input[name="year"]    1996
    Fill Text    input[name="volume"]    40
    Fill Text    input[name="pages"]    5-51
    Click    button >> text=Lisää viite
    Get Title    ==    references
    Fill Text    input[name="query"]    Analyysi
    Click    button >> text=Hae
    Get Text    body    *=    Hakutulokset haulle "Analyysi" (0):
    Get Text    body    *=    Viitteitä ei ole vielä lisätty.
