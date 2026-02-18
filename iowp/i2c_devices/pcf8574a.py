from .pcf8574 import PCF8574

class PCF8574A(PCF8574):
    """
    Implementation of PCF8574 as a virtual IowPort via I2C.
    """
    NAME = "PCF8574A"
    CLASS = 0x7   # PCF8547A Base address 0x20
    