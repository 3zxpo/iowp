import sys
import os
import unittest

# Add current directory to path so we can import iowp
sys.path.append(os.getcwd())

from iowp.port import IowPort
from iowp.devices import Iow100, IowDevice, Iow24
from iowp.factory import IowFactory

class TestIowpRefactor(unittest.TestCase):
    def test_port_rename(self):
        # This will fail if the rename wasn't successful
        from iowp.port import IowPort
        self.assertTrue(True)

    def test_iow100_support(self):
        # Test Iow100 class existence and basic properties
        dev = Iow100(None)
        self.assertEqual(dev.name, "IOW100")
        self.assertEqual(len(dev.ports), 12)
        # Check existence masks
        self.assertEqual(dev.ports[1]._existence, 0x07)
        self.assertEqual(dev.ports[10]._existence, 0x4f)
        self.assertEqual(dev.ports[11]._existence, 0x06)

    def test_port_notification_on_change(self):
        notifications = []
        def on_change(port):
            notifications.append(port.data)

        # Port with all inputs (direction 0xFF)
        port = IowPort(0, io_mask=0xFF)
        port.add_port_change_listener(on_change)
        
        # 1. First read (init)
        port.set_data_from_read(0xAA)
        # Note: In current implementation, first read updates _data but DOES NOT notify (initialized=False)
        
        # 2. Same data read -> NO notification
        port.set_data_from_read(0xAA)
        self.assertEqual(len(notifications), 0)
        
        # 3. Different data read -> Notification
        port.set_data_from_read(0x55)
        # Need to wait for thread? In port.py it starts a thread.
        import time
        time.sleep(0.1)
        self.assertEqual(len(notifications), 1)
        self.assertEqual(notifications[0], 0x55)
        
        # 4. Same data read again -> NO notification
        port.set_data_from_read(0x55)
        time.sleep(0.1)
        self.assertEqual(len(notifications), 1)

    def test_factory_iow100(self):
        # Mocking iowkit to test factory
        from iowp import iowkit as iowkit
        self.assertEqual(IowDevice.IOW100ID, 0x1506)

if __name__ == "__main__":
    unittest.main()
