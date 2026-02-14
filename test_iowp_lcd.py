from iowp.factory import IowFactory
from iowp.lcd import LCD2x40
import time
import sys

def main():
    factory = IowFactory.get_instance()
    if len(factory.get_devices()) == 0:
        print("No IO-Warrior devices found.")
        return

    dev = factory.get_iow_device(0)
    print(f"Using device: {dev}")

    lcd = LCD2x40()
    dev.add_special_mode_function_impl(lcd)
    print("LCD Mode enabled.")
    print(dev)

    try:
        print("Clearing LCD...")
        lcd.clear_lcd()
        time.sleep(0.5)

        print("Writing lines...")
        lcd.write_line(1, True, "Hello iowp!")
        lcd.write_line(2, True, "LCD 2x16 Ready")
        time.sleep(2)

        print("Testing cursor movement...")
        lcd.set_cursor(1, 7)
        lcd.set_cursor_on()
        time.sleep(1)
        lcd.set_cursor_off()

        print("Testing special characters (smiley)...")
        smiley = [
            0b00000,
            0b01010,
            0b01010,
            0b00000,
            0b10001,
            0b01110,
            0b00000,
            0b00000
        ]
        lcd.set_special_char(0, smiley)
        lcd.set_cursor(2, 16)
        lcd.write_string(chr(0))
        time.sleep(2)

        print("Testing vertical bars (8 special chars)...")
        c0 = [0x1f, 0x1f, 0x1f, 0x1f, 0x1f, 0x1f, 0x1f, 0x1f]
        c1 = [0x1f, 0x1f, 0x1f, 0x1f, 0x1f, 0x1f, 0x1f, 0x00]
        c2 = [0x1f, 0x1f, 0x1f, 0x1f, 0x1f, 0x1f, 0x00, 0x00]
        c3 = [0x1f, 0x1f, 0x1f, 0x1f, 0xff, 0x00, 0x00, 0x00]
        c4 = [0x1f, 0x1f, 0x1f, 0x1f, 0x00, 0x00, 0x00, 0x00]
        c5 = [0x1f, 0x1f, 0x1f, 0x00, 0x00, 0x00, 0x00, 0x00]
        c6 = [0x1f, 0x1f, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00]
        c7 = [0x1f, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00]
        
        lcd.set_special_char(0, c0)
        lcd.set_special_char(1, c1)
        lcd.set_special_char(2, c2)
        lcd.set_special_char(3, c3)
        lcd.set_special_char(4, c4)
        lcd.set_special_char(5, c5)
        lcd.set_special_char(6, c6)
        lcd.set_special_char(7, c7)
        
        lcd.write_line(1, True, "\x00\x01\x02\x03\x04\x05\x06\x07")
        time.sleep(2)

        print("Testing car pseudo-graphic (6 special chars)...")
        a0 = [0x00, 0x00, 0x01, 0x0f, 0x1f, 0x1f, 0x0f, 0x06]
        a1 = [0x0f, 0x1f, 0x1f, 0x1f, 0x1f, 0x1f, 0x00, 0x00]
        a2 = [0x1c, 0x1c, 0x1e, 0x1e, 0x1f, 0x1f, 0x1e, 0x0c]
        a3 = [0x07, 0x07, 0x0f, 0x0f, 0x1f, 0x1f, 0x0f, 0x06]
        a4 = [0x1e, 0x1f, 0x1f, 0x1f, 0x1f, 0x1f, 0x00, 0x00]
        a5 = [0x00, 0x00, 0x10, 0x1e, 0x1f, 0x1f, 0x1e, 0x0c]
        
        lcd.set_special_char(0, a0)
        lcd.set_special_char(1, a1)
        lcd.set_special_char(2, a2)
        lcd.set_special_char(3, a3)
        lcd.set_special_char(4, a4)
        lcd.set_special_char(5, a5)
        
        lcd.write_line(1, True, "\x00\x01\x02  \x03\x04\x05")
        time.sleep(2)

        print("Moving car sprite...")
        lcd.move_sprite(1, ["\x03\x04\x05"], 200)
        time.sleep(2)

        print("Testing rotating bar animation...")
        d0 = [0x00, 0x04, 0x04, 0x04, 0x04, 0x04, 0x00, 0x00]
        d1 = [0x00, 0x01, 0x02, 0x04, 0x08, 0x10, 0x00, 0x00]
        d2 = [0x00, 0x00, 0x00, 0x1f, 0x00, 0x00, 0x00, 0x00]
        d3 = [0x00, 0x10, 0x08, 0x04, 0x02, 0x01, 0x00, 0x00]
        
        lcd.set_special_char(0, d0)
        lcd.set_special_char(1, d1)
        lcd.set_special_char(2, d2)
        lcd.set_special_char(3, d3)
        
        lcd.move_sprite(1, ["\x00", "\x01", "\x02", "\x03"], 200)
        
        for i in range(2, lcd.rows + 1):
            lcd.move_sprite(i, ["\x00", "\x01", "\x02", "\x03"], 150)
            
        time.sleep(2)

        print("Clearing LCD...")
        lcd.clear_lcd()
        print("Done.")
    except Exception as e:
        print(f"An error occurred: {e}")
    # Device remains open as it's a factory instance, 
    # but we could close it if needed.

if __name__ == "__main__":
    main()
