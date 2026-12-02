*** Settings ***
Resource    resource.robot
Suite Setup    Open And Configure Browser
Suite Teardown    Close Browser

*** Test Cases ***

# Hyväksymisehdot:
# 1. Käyttäjä voi avata BibTeX-näkymän Generoi-painikkeella.
# 2. Kaikki tallennetut viitteet näytetään BibTeX-muodossa.
# 3. BibTeX-tuloste sisältää viitteiden tiedot.

Can generate BibTeX for saved references
    Go To    ${HOME_URL}/reset_db
    Go To    ${ADDREFERENCE_URL}
    Click    text=Artikkeli
    Get Title    ==    article
    Fill Text    input[name="author"]    Maria Mäkinen
    Fill Text    input[name="title"]    Kesä
    Fill Text    input[name="journal"]    Helsingin Sanomat
    Fill Text    input[name="year"]    2025
    Fill Text    input[name="volume"]    40
    Fill Text    input[name="number"]    001
    Fill Text    input[name="pages"]    5-56
    Click    button >> text=Lisää viite
    Go To  ${ADDREFERENCE_URL}
	Click  text=Konferenssijulkaisu
	Get Title  ==  inproceedings
	Fill Text  input[name="author"]  Aino Asiantuntija
	Fill Text  input[name="title"]  Tärkeä konferenssi koskien kaikkia asioita
	Fill Text  input[name="booktitle"]  Kaikkien asioiden konferenssi
	Fill Text  input[name="year"]  2012
	Fill Text  input[name="editor"]  Eija Eines
    Click    button >> text=Lisää viite
    Get Title    ==    references
    Click    text=Generoi BibTeX

    Get Text    body    *=    @article
    Get Text    body    *=    @inproceedings
