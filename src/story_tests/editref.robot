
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
    Click    a[href="/article/edit_reference/1"]
    Get Title    ==    edit_article
    Fill Text    input[name="title"]    Syksy
    Click    button >> text=Tallenna muutokset
    Get Title    ==    references
    Get Text    body    *=    Syksy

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
    Click    a[href="/article/edit_reference/1"]
    Get Title    ==    edit_article
    Fill Text    input[name="title"]    Kesä
    Click    text=Takaisin
    Get Title    ==    add_reference
    Go To    ${HOME_URL}/references
    Get Title    ==    references
    Get Text    body    *=    Kesä
    Get Text    body    not contains    Kevät




