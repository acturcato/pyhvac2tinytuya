# pyhvac2tinytuya
Direct generating IR codes for various A/C devices from 'pyhvac' to 'tinytuya' libraries.

'pyhvac2tinytuya' generates infrared commands for air conditioners and heat pumps, in pure Python.
Give it a brand, a model and the state you want (power, mode, setpoint and fan); it returns the IR signal ('Base64' or 'head/key' formats), ready for a **Tuya IR blaster** using 'tinytuya' library.

Credits for:
- pyhvac - https://github.com/frawau/pyhvac
- tinytuya - https://github.com/jasonacox/tinytuya
  
## Installation
Create the application directory:
```
mkdir myApp
cd myApp
```
Download **all files** from 'pyhvac2tinytuya' repository to created directory.
```
git clone https://github.com/acturcato/pyhvac2tinytuya.git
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
pip install ./pyhvac2tinytuya
```
  
## Test the installation
Create and execute the script `test_initial.py`:
```python
from pyhvac2tinytuya import convert2b64, convert2headkey

# Convert to Base64 format
b64 = convert2b64('Midea', 'COOLIX protocol', True, 'cool', 23, 'auto')
print(b64)
# Output:
# VBJAESgCeA...AngGKAI=

# Convert to 'head/key' pair
head, key = convert2headkey('Midea', 'COOLIX protocol', False, 'cool', 23, 'auto')
print(head)
# Output:
# 010ED80000000000040015003F00AD00C7

print(key)
# Output:
# 01$$0030B24D7B84E01F@%$$0030B24D7B84E01F@$
```
  
## Full example
Create and execute the script `test_full.py`:
```python
from pyhvac2tinytuya import convert2b64, convert2headkey

# Convert to Base64 format
b64 = convert2b64('Daikin', 'DAIKIN216 protocol', True, 'cool', 21, 'auto')

# Convert to 'head/key' pair
head, key = convert2headkey('Daikin', 'DAIKIN216 protocol', False, 'cool', 21, 'auto')

# Send the code to IR-Blaster
from tinytuya.Contrib import IRRemoteControlDevice

# Set the IR device
ir_device = IRRemoteControlDevice(dev_id = 'eb...', address = '192.168.x.y', local_key = 'H..ec', version = 3.5, control_type = 1, persist = False)

# Option 1: Send command from 'Base64' format
ir_device.send_button(b64)

# Option 2: Send command from 'head/key' pair
ir_device.send_key(head, key)
```
