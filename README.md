## MIDI DJ controller to axis

A simple FreePIE script for converting a MIDI DJ deck into an axis that can be used in games (or elsewhere).  
This repository exists because setting this up was a minor headache on Windows 11

## HOW TO USE

1. Install a Windows 11 compatible version of vJoy (e.g. https://github.com/BrunnerInnovation/vJoy), download both the installer and SDK.
2. Install FreePIE https://github.com/AndersMalmgren/FreePIE
3. Setup vJoy, only X axis is stricly needed, but more buttons and axes can be added if needed
4. Copy vJoyInterface.dll from SDK to FreePIE directory, otherwise there will be a warning about incompatible driver and DLL and it does not work (copying vJoyInterfaceWrap.dll from vJoy x86 directory might also be required but not tested)
5. Start FreePIE, open ddj_control.py and run it. Open the monitor tab and check whether channel and value are correct, otherwise change them as needed
6. Open vJoy Monitor, verify that the axis sensitivity is good, otherwise adjust it as necessary
