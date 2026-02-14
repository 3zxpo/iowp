from iowp import IowFactory, I2C
import time

def test_i2c_scan():
    print("Testing IOWP I2C Scan...")
    
    factory = IowFactory()
    count = factory.open_all_devices()
    if count == 0:
        print("No devices found.")
        return
        
    try:
        # Get the first device
        dev = factory.get_iow_device(0)
        print(f"Using device: {dev.name} ({dev.serial})")
        
        # Add I2C Special Mode
        i2c = I2C(I2C.I2C_SPEED_100KHZ)
        dev.add_special_mode_function_impl(i2c)
        print("I2C Special Mode enabled.")

        print(dev)


        print("Scanning I2C bus (0x00 - 0x7F)...")
        found = []
        for addr in range(0, 128):
            # Try a simple 0-byte write to see if device ACKs
            # In I2C, addr is often 7-bit, we shift it and add 0 for write
            i2c_addr = (addr << 1)
            try:
                # To probe, we send the address itself as the first data byte
                # If it's a 'write' probe, we just send the address with R/W bit = 0
                i2c.write_i2c(i2c_addr, [i2c_addr])
                print(f"Found device at 7-bit addr: 0x{addr:02X} (8-bit: 0x{i2c_addr:02X})")
                found.append(addr)
            except IOError:
                # No ACK
                pass
            except Exception as e:
                print(f"Error at 0x{addr:02X}: {e}")
                
        if not found:
            print("No I2C devices acknowledged.")
        else:
            print(f"Scan complete. Found {len(found)} device(s).")
            
    finally:
        factory.close_all_devices()

if __name__ == "__main__":
    test_i2c_scan()
