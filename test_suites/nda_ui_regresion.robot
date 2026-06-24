*** Settings ***
Resource      ../resource/nda_ui_keywords.robot


*** Variables ***


*** Test Cases ***
Install Software ON IOSXR
    Login NDA Application
    Install IOSXR Image
    Close NDA Application
