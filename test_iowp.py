from iowp import IowFactory

def test_iowp():
    print("Testing IOWP Package...")
    
    factory = IowFactory()
    count = factory.open_all_devices()
    print(f"Found {count} devices.")
    
    print("\nFactory Status:")
    print(factory)
    
    devices = factory.get_devices()
    for i, dev in enumerate(devices):
        print(f"\n--- Device {i+1} ---")
        print(f"Type: {type(dev).__name__}")
        print(f"Serial: {dev.serial}")
        print(f"Handle: {dev.handle}")
        print(f"Ports: {len(dev.ports)}")
        
        for port in dev.ports:
            print(f"  Port {port.index}: Data={hex(port.data)} Dir={hex(port.direction)}")
            
    # Clean up
    factory.close_all_devices()

if __name__ == "__main__":
    test_iowp()
