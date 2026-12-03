*** Settings ***
Resource  resource.robot
Suite Setup  Open And Configure Browser
Suite Teardown  Close Browser


*** Test Cases ***

# Hyväksymisehdot:
# 1. Nettisivun sisältö on keskitetty.
# 2. Sivulla on yhtenäinen vaaleansininen taustaväri.
# 3. Lähdeviitteet esitetään selkeissä laatikoissa.
# 4. Navigaatiovalikko näkyy sivun yläosassa ja aktiivinen sivu erottuu muista linkeistä.

Base page has navigation menu
    Go To  ${HOME_URL}

    Wait For Elements State  css=nav  visible

    ${links}=  Get Element Count  css=nav a
    Should Be Equal As Integers  ${links}  3

Base page has light blue background
    Go To  ${HOME_URL}

    ${color}=  Get Style  css=body  background-color
    Should Be Equal  ${color}  rgb(173, 216, 230)


Base page main content is visible
    Go To  ${HOME_URL}

    Wait For Elements State  css=main  visible


Current page is highlighted in navigation
    Go To  ${HOME_URL}

    ${active}=  Get Element Count  css=nav a.active
    Should Be Equal As Integers  ${active}  1

Navigation menu contains correct links
    Go To  ${HOME_URL}

    Get Element  css=nav a[href="/"]
    Get Element  css=nav a[href="/references"]
    Get Element  css=nav a[href="/add_reference"]

Navigation menu is visible on mobile screen
    Set Viewport Size  375  812
    Go To  ${HOME_URL}

    Wait For Elements State  css=nav  visible

    ${links}=  Get Element Count  css=nav a
    Should Be Equal As Integers  ${links}  3

    Set Viewport Size  1280  800