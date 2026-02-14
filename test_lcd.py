from iowp import iowkit as iowkit
import time
import sys

def test_lcd():
    print("Opening IO-Warrior device...")
    dev = iowkit.IowKitOpenDevice()
    if not dev:
        print("No device found.")
        sys.exit(1)
        
    print(f"Device found: {dev}")
    
    # 1. Enable LCD Mode on Pipe 1 (Interface 1)
    # Report ID 0x04: Enable/Disable LCD
    # Byte 0: Report ID (0x04)
    # Byte 1: Enable (0x01)
    # Bytes 2-63: Reserved/0x00
    
    enable_report = [0x00] * 64
    enable_report[0] = 0x04
    enable_report[1] = 0x01 # Enable
    
    res = iowkit.IowKitWrite(dev, iowkit.IOW_PIPE_SPECIAL_MODE, enable_report, 64)
    if res <= 0:
        print("Failed to enable LCD mode.")
        sys.exit(1)
        
    print("LCD Mode Enabled.")
    time.sleep(0.1) # Give it a moment
    
    # Helper to send LCD data/commands via Report ID 0x05
    # Report ID 0x05: LCD Data/Command
    # Byte 0: Report ID (0x05)
    # Byte 1: Flags (Bit 7: RS, Bits 0-5: Count)
    # Bytes 2..N: Data
    def send_lcd(rs, data_bytes):
        # Max 62 bytes payload per report
        chunk_size = 60 # Safe chunk size
        
        for i in range(0, len(data_bytes), chunk_size):
            chunk = data_bytes[i:i+chunk_size]
            count = len(chunk)
            
            flags = count
            if rs:
                flags |= 0x80 # Set RS bit for Data
            
            report = [0x00] * 64
            report[0] = 0x05
            report[1] = flags
            
            for j in range(count):
                report[2+j] = chunk[j]
                
            iowkit.IowKitWrite(dev, iowkit.IOW_PIPE_SPECIAL_MODE, report, 64)
            time.sleep(0.005) # Small delay for processing

    # 2. Initialize LCD (Standard HD44780 Sequence)
    # Many LCDs need a specific init sequence if not auto-handled.
    # We assume standard 4-bit or 8-bit mode initialization commands.
    # IO-Warrior handles the physical interface (4-bit/8-bit wiring details usually).
    # We just send logical commands.
    
    print("Initializing LCD...")
    
    # Function Set: 8-bit, 2 Line, 5x7 Dots
    # Command: 0x38
    send_lcd(False, [0x38, 0x38, 0x38]) # Sometimes repeated for stability
    
    # Display On/Off Control: Display On, Cursor Off, Blink Off
    # Command: 0x0C (0000 1100)
    send_lcd(False, [0x0C])
    
    # Clear Display
    # Command: 0x01
    send_lcd(False, [0x01])
    time.sleep(0.05) # Clear longer delay
    
    # Entry Mode Set: Increment, No Shift
    # Command: 0x06
    send_lcd(False, [0x06])
    
    # 3. Write "Hello" to Line 1
    print("Writing 'Hello World'...")
    
    # Line 1 starts at 0x00 (DDRAM Address)
    send_lcd(False, [0x80]) # Set DDRAM Address 0x00
    
    line1_text = [ord(c) for c in "Hello"]
    send_lcd(True, line1_text)
    
    # 4. Write "World" to Line 2
    # Line 2 typically starts at 0x40. 
    # Set DDRAM Address 0x40 -> Command 0x80 | 0x40 = 0xC0
    send_lcd(False, [0xC0])
    
    line2_text = [ord(c) for c in "World"]
    send_lcd(True, line2_text)
    
    print("Done.")
    
    # Do we disable LCD mode? Usually not required if we want it to stay.
    # But for clean exit of script:
    # dev.close() handles cleanup.

if __name__ == "__main__":
    test_lcd()
