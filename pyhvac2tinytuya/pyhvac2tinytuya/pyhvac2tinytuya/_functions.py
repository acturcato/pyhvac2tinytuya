def _convert2pulses(brand, model, power, mode, temp, fan):
    #Docstrings
    '''
    This function aims to automate the calculation of the pulse array.
    '''
    
    from pyhvac import registry
    from pyhvac.state import HvacState

    #device = registry.get_device("Midea", "COOLIX protocol")   # Midea with Coolix protocol
    device = registry.get_device(brand, model)
    
    #command = device.encode(None, HvacState(True, "cool", 21.0, fan="auto"))   # Mode: 'cool' Temp: 21ºC Fan: 'auto'
    command = device.encode(None, HvacState(power, mode, temp, fan=fan))

    # Remove the last value from array (the secret!)
    pulses = command.signal.pulses[:-1]
    
    return pulses
    
    
def convert2b64(brand, model, power, mode, temp, fan) -> str:
    #Docstrings
    '''
    This function aims to automate the calculation of code in 'Base64' format (for 'tinytuya' library).
    Parameters:
    -----------
    * ``brand`` = string
        Brand of AC device (from 'pyhvac' library).
    * ``model`` = string
        Model of AC device/protocol (from 'pyhvac' library).
    * ``power`` = bool
        true: Power ON
        false: Power OFF
    * ``mode`` = string
        'cool': Cooling
        'heat': Heating
        'fan': Only fan
    * ``temp`` = int or float
        Temperature set-point
    * ``fan`` = string
        Fan Mode
        'auto': Auto
        'low': Low
        'med': Medium
        'high': High
    '''

    from tinytuya.Contrib import IRRemoteControlDevice

    # Convert to Pulses
    pulses = _convert2pulses(brand, model, power, mode, temp, fan)
    
    # Convert to Base64 format
    b64 = IRRemoteControlDevice.pulses_to_base64(pulses)

    return b64


def convert2headkey(brand, model, power, mode, temp, fan) -> (str, str):
    #Docstrings
    '''
    This function aims to automate the calculation of code in 'head' and 'key' formats (for use with 'tinytuya' library).
    Parameters:
    -----------
    * ``brand`` = string
        Brand of AC device (from 'pyhvac' library).
    * ``model`` = string
        Model of AC device/protocol (from 'pyhvac' library).
    * ``power`` = bool
        true: Power ON
        false: Power OFF
    * ``mode`` = string
        'cool': Cooling
        'heat': Heating
        'fan': Only fan
    * ``temp`` = int or float
        Temperature set-point
    * ``fan`` = string
        Fan Mode
        'auto': Auto
        'low': Low
        'med': Medium
        'high': High
    '''

    from tinytuya.Contrib import IRRemoteControlDevice

    # Convert to Pulses
    pulses = _convert2pulses(brand, model, power, mode, temp, fan)
    
    # Get the head/key pair
    headkey = IRRemoteControlDevice.pulses_to_head_key(pulses)
    
    if headkey:
        head, key = headkey
    
    return head, key


def convert2pronto(brand, model, power, mode, temp, fan) -> str:
    #Docstrings
    '''
    This function aims to automate the calculation of PRONTO code.
    Parameters:
    -----------
    * ``brand`` = string
        Brand of AC device (from 'pyhvac' library).
    * ``model`` = string
        Model of AC device/protocol (from 'pyhvac' library).
    * ``power`` = bool
        true: Power ON
        false: Power OFF
    * ``mode`` = string
        'cool': Cooling
        'heat': Heating
        'fan': Only fan
    * ``temp`` = int or float
        Temperature set-point
    * ``fan`` = string
        Fan Mode
        'auto': Auto
        'low': Low
        'med': Medium
        'high': High
    '''
    
    from pyhvac import registry
    from pyhvac.ir.formats import to_pronto
    from pyhvac.state import HvacState

    device = registry.get_device(brand, model)
    
    command = device.encode(None, HvacState(power, mode, temp, fan=fan))

    pronto_pkt = to_pronto(command.signal)
    
    return pronto_pkt


def convert_pronto2headkey(pronto_pkt) -> (str, str):
    #Docstrings
    '''
    This function aims to automate the calculation of code in 'head' and 'key' formats (for use with 'tinytuya' library).
    Parameters:
    -----------
    * ``pronto_pkt`` = string
        PRONTO code.
    '''

    from tinytuya.Contrib import IRRemoteControlDevice
    
    # Get the head/key pair
    headkey = IRRemoteControlDevice.pronto_to_head_key(pronto_pkt)

    if headkey:
        head, key = headkey

    return head, key
