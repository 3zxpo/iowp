import time
from iowp import IowFactory

class MyListener:
    def port_changed(self, port):
        print(f"\n[EVENT] Port {port.index} changed! New data: {bin(port.data)}")
        if not port.is_bit_set(1):
            print(">>> Button P2.1 is pressed (Clear)")
        else:
            print(">>> Button P2.1 is released (Set)")

def main():
    print("Testing IOW28 IO and Listeners (Refined)...")
    factory = IowFactory.get_instance()
    
    # Get IOW28 (or any device for testing)
    try:
        dev = factory.get_iow28_device()
    except ValueError:
        try:
            print("IOW28 not found, trying IOW24 for testing...")
            dev = factory.get_iow24_device()
        except ValueError:
            dev = None
        
    if not dev:
        print("No suitable device found for test.")
        return

    print(f"Using device: {dev.name} ({dev.serial})")
    
    # 1. Flash LED 3 times (Evaluation Kit P2.0 is LED)
    # We use port index 2 (P2)
    port_idx = 2 if dev.name == "IOW28" else 0 # Use Port 0 for IOW24
    
    print(f"Flashing LED on Port {port_idx}.0...")
    dev.set_direction(port_idx, 0xFE) # Bit 0 output, Bit 1 input (for button)
    
    for _ in range(3):
        dev.clear_bit(port_idx, 0) # LED on (Open Drain, 0 = Sink/ON)
        dev.write_io_ports()
        time.sleep(0.2)
        dev.set_bit(port_idx, 0) # LED off
        dev.write_io_ports()
        time.sleep(0.2)
        
    # 2. Setup Listener for P2.1 (Button)
    print(f"Setting up listener for Port {port_idx}...")
    listener = MyListener()
    dev.get_port(port_idx).add_port_change_listener(listener)
    
    # 3. Enable Autonomous Mode (Pipe 0 Read Thread)
    print("Enabling Autonomous Mode... (Press the button on your Eval Kit)")
    dev.set_autonomous_mode(True)
    
    try:
        # Loop for 10 seconds to catch events
        start_time = time.time()
        while time.time() - start_time < 10:
            time.sleep(0.1)
    finally:
        print("Stopping test...")
        dev.close()

if __name__ == "__main__":
    main()
