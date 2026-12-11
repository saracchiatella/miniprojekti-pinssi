
*** Settings ***
Resource    resource.robot
Suite Setup    Open And Configure Browser
Suite Teardown    Close Browser

*** Test Cases ***

# Hyväksymisehdot:
# 1. Käyttäjä voi valita viitteen BibTeX-generointia varten.
# 2. Käyttäjä voi generoida valitusta viitteestä BibTeX-tiedoston.
# 3. Generoidun BibTeX-tiedoston latauslinkki näytetään käyttäjälle.

Can Generate BibTeX for Selected Article Reference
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
    Check Checkbox    input[name="remove"][value="article:1"]
    Click    button >> text=Generoi BibTeX
    Get Text    body    *=    Valitut viitteet tallennettiin .bib-tiedostoiksi. Lataa tiedosto tästä:
    Get Text    body    *=    Generoidut BibTeX-viitteet
    Get Text    body    *=    article1.bib


# Hyväksymisehdot:
# 1. Käyttäjä voi valita useamman viitteen BibTeX-generointia varten.
# 2. Jokaisesta valitusta viitteestä generoidaan oma BibTeX-tiedosto.
# 3. Kaikkien generoitu­jen tiedostojen latauslinkit näytetään.

Can Generate BibTeX for Multiple References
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
    Go To    ${ADDREFERENCE_URL}
    Click    text=Artikkeli
    Fill Text    input[name="author"]    Maria Mäkinen
    Fill Text    input[name="title"]    Kesä
    Fill Text    input[name="journal"]    Helsingin Sanomat
    Fill Text    input[name="year"]    2025
    Fill Text    input[name="volume"]    39
    Fill Text    input[name="pages"]    5-56
    Click    button >> text=Lisää viite
    Get Title    ==    references
    Check Checkbox    input[name="remove"][value="article:1"]
    Check Checkbox    input[name="remove"][value="article:2"]
    Click    button >> text=Generoi BibTeX
    Get Text    body    *=    Valitut viitteet tallennettiin .bib-tiedostoiksi. Lataa tiedosto tästä:
    Get Text    body    *=    article1.bib
    Get Text    body    *=    article2.bib


# Hyväksymisehdot:
# 1. Käyttäjä voi yrittää generoida BibTeX-tiedostoja.
# 2. Jos käyttäjä ei ole valinnut yhtään viitettä, käyttäjälle näytetään ilmoitus valittavien viitteiden puuttumisesta.

Can Generate BibTeX Without Selecting References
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
    Click    button >> text=Generoi BibTeX
    Get Text    body    *=    Valitse ensin viitteet, jotka haluat tallentaa BibTeX-tiedostoiksi.
