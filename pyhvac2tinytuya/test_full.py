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