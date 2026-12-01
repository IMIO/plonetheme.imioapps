*** Settings ***
Documentation  Search with an implicit wildcard (F12).
...            Plone selectors are in ui_plone6.robot.
Resource  plonetheme_imioapps.robot
Test Setup  Open test browser
Test Teardown  Close all browsers


*** Test Cases ***
A search for the beginning of a word finds the document
    Log in as the manager
    Go to  ${PLONE_URL}
    Search with the search box  Corresp
    The search results contain  ${DOC_TITLE}

A tag link lists the tagged content
    [Documentation]  Plone 4 bug: the implicit wildcard turns a search without text into SearchableText=*,
    ...              which finds nothing.
    Log in as the manager
    Go to  ${DOC_URL}
    Click the tag  mail
    The search results contain  ${DOC_TITLE}
