# pyhvac2tinytuya
Direct generating IR codes for various A/C devices from 'pyhvac' to 'tinytuya' libraries.

'pyhvac2tinytuya' generates infrared commands for air conditioners and heat pumps, in pure Python.
Give it a brand, a model and the state you want (power, mode, setpoint, fan...); it returns the IR signal (Base64 or head/key formats), ready for a Tuya IR blaster using 'tinytuya' library.

Credits for:
pyhvac - https://github.com/frawau/pyhvac
tinytuya - https://github.com/jasonacox/tinytuya
IRremoteESP8266 - https://github.com/crankyoldgit/IRremoteESP8266
SmartIR - https://github.com/smartHomeHub/SmartIR

## Installation
Create the application directory:
```
mkdir myApp
cd myApp
```
Download **all files** from 'pyhvac2tinytuya' repository to created directory.
```
```
Create the environment:
```
python -m venv env
```
Activate the environment:
```
source ./env/bin/activate
```
Install the library:
```
pip install -e ./pyhvac2tinytuya
```

Continue...
