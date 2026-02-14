from iowp import iowkit as iowkit
import sys
import ctypes

def test_iowkit():
    print("Testing iowkit module...")
    
    # Check version
    print(f"Version: {iowkit.IowKitVersion()}")
    
    # Open devices
    # Open devices
    # IowKitOpenDevice() opens all devices and returns the handle to the first one
    first_handle = iowkit.IowKitOpenDevice()
    if not first_handle:
        print("No IO-Warrior devices found (Expected if none connected).")
    else:
        num_devs = iowkit.IowKitGetNumDevs()
        print(f"Number of devices found: {num_devs}")
        
        for i in range(1, num_devs + 1):
            handle = iowkit.IowKitGetDeviceHandle(i)
            print(f"\n--- Device {i} ---")
            print(f"Handle: {handle}")
            
            # Get details
            pid = iowkit.IowKitGetProductId(handle)
            print(f"Product ID: {hex(pid)}")
            
            rev = iowkit.IowKitGetRevision(handle)
            print(f"Revision: {hex(rev)}")
            
            # Test Serial
            serial_buf = ctypes.create_unicode_buffer(20)
            if iowkit.IowKitGetSerialNumber(handle, serial_buf):
                print(f"Serial: {serial_buf.value}")
            else:
                print("Failed to get serial or no serial.")

            # We don't close here inside the loop because we might want to keep others open?
            # actually IowKitCloseDevice implementation might be tricky.
            # let's just close the first handle at the end as before, or loop close at the very end.

        # Clean up
        # The wrapper currently doesn't have a "Close All" that is explicit unless we iterate.
        # But for this test script, closing the first one is what we did before.
        # To be clean, let's close all.
        for i in range(1, num_devs + 1):
             h = iowkit.IowKitGetDeviceHandle(i)
             iowkit.IowKitCloseDevice(h)

if __name__ == "__main__":
    try:
        test_iowkit()
    except Exception as e:
        print(f"Test failed with error: {e}")
        import traceback
        traceback.print_exc()
