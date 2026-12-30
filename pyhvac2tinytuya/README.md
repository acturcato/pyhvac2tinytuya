# pyhvac2tinytuya
  
## Installation
Create the application directory:
```
mkdir myApp
cd myApp
```
Create the environment:
```
python -m venv env
```
Activate the environment:
```
source ./env/bin/activate
```
Download **all files** from 'pyhvac2tinytuya' repository to the created directory.
```
git clone https://github.com/acturcato/pyhvac2tinytuya.git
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

Create and execute the script `test_initial2.py`:
```python
from pyhvac2tinytuya import convert2pronto, convert_pronto2headkey

# Convert to 'PRONTO' format
pronto = convert2pronto('Midea', 'COOLIX protocol', True, 'cool', 23, 'auto')
print(pronto)
# Output:
# 0000 006D 0064 ... 003F 0015 0FA2

# Convert to 'head/key' pair (from PRONTO)
head, key = convert_pronto2headkey(pronto)
print(head)
# Output:
# 010ED80000000000050015003F00AD00C70F9F
print(key)
# Output:
# 01$$0030B24DBF4050AF@%$$0030B24DBF4050AF@^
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
