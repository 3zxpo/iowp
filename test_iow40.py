import time
import sys
from iowp import IowFactory

class Iow40IoTest:
    """
    Test class for IOW40 starter kit board.
    Requirements: just a soldered IOW40 starter kit with a key and 8 led.
    Converted from de.wagner_ibw.examples.Iow40IoTest.java
    """
    def __init__(self):
        self.devs = IowFactory.get_instance()
        if not self.devs.get_devices():
            print("Cannot find any connected IOW device(s)!")
            sys.exit(-1)
        self.dev40 = None
        self.duration_in_secs = 0 # if 0 then endless

    def port_changed(self, port):
        """
        Port changed callback.
        Equivalent to Java's portChanged(IowPort port).
        """
        # print(f"\nIN  portChanged (index:{port.index}),{port}")

        if port.index == 0:
            if not port.is_bit_set(0):
                # print(f"OUT portChanged (index:3),{self.dev40.get_port(3)}")
                print("P0.0 is clear")
                self.dev40.clear_bit(3, 0) # led 0 on
                self.dev40.write_io_ports()
            else:
                # print(f"OUT portChanged (index:3),{self.dev40.get_port(3)}")
                print("P0.0 is set")
                self.dev40.set_bit(3, 0) # led 0 off
                self.dev40.write_io_ports()

    def doit(self):
        pause = 0.200 # 200 ms
                
        try:
            self.dev40 = self.devs.get_iow40_device()
            self.dev40.set_direction(3, 0x00) # all bits output
            
            self.dev40.set_port(3, 0x00) # all led on
            self.dev40.write_io_ports()
            time.sleep(pause)

            # Led 0..7 off one by one
            for i in range(8):
                self.dev40.set_port(3, 1 << i)
                self.dev40.write_io_ports()
                time.sleep(pause)

            self.dev40.set_port(3, 0xFF) # all led off
            self.dev40.write_io_ports()
            time.sleep(pause)

            # Led 0..7 on one by one
            for i in range(8):
                self.dev40.set_port(3, 0xFF ^ (1 << i))
                self.dev40.write_io_ports()
                time.sleep(pause)
            
            self.dev40.set_port(3, 0xFF) # all led off
            self.dev40.write_io_ports()
            time.sleep(pause)
            
            # Activate io port change listener
            self.dev40.set_autonomous_mode(True)            
            print(self.dev40)
            self.dev40.get_port(0).add_port_change_listener(self)
            print(self.dev40)
            
            if self.duration_in_secs > 0:
                time.sleep(self.duration_in_secs)
            else:
                print("Running endless loop. Press Ctrl+C to exit.")
                while True: # endless loop
                    time.sleep(10)
            
        except KeyboardInterrupt:
            print("\nStopping...")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            if self.dev40:
                self.dev40.set_bit(3, 0) # led 0 off
                self.dev40.write_io_ports()
                self.dev40.set_autonomous_mode(False)
                self.devs.close_all_devices()

def main():
    iot = Iow40IoTest()
    iot.doit()

if __name__ == "__main__":
    main()
