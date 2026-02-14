from iowp.port import IowPort

def test_iowport_logic():
    print("Testing IowPort logic (matching Java reference)...")
    
    # Port with mask 0x0F (Bits 0-3 are Inputs, 4-7 are Outputs)
    port = IowPort(0, io_mask=0x0F)
    print(f"Initial: {port}")
    
    # 1. Setting bits on inputs should be IGNORED (in terms of internal data for writing)
    # Note: IowPort init sets _data = io_mask if initial_data is None.
    # So bit 0 starts as 1 (Input/Pullup).
    print(f"Initial Bit 0: {port.is_bit_set(0)}")
    assert port.is_bit_set(0) == True, "Initial bit 0 should be 1 (Pullup)"
    
    # Try to CLEAR it - should be IGNORED because it's an input
    port.clear_bit(0)
    print(f"After clear_bit(0) [Input]: {port} - Expected: Bit 0 remains 1")
    assert port.is_bit_set(0) == True, "Input bit should not be clearable via clear_bit"
    
    # Try to SET it (if it was 0) - we must set it to 0 first via initial_data to test
    port2 = IowPort(0, io_mask=0x0F, initial_data=0x00)
    print(f"Port2 (init 0) Bit 0: {port2.is_bit_set(0)}")
    port2.set_bit(0)
    print(f"After set_bit(0) on Input (init 0): {port2.is_bit_set(0)}")
    assert port2.is_bit_set(0) == False, "Input bit should not be settable via set_bit"
    
    # 2. Setting bits on outputs should WORK
    port.set_bit(4)
    print(f"After set_bit(4) [Output]: {port} - Expected: Bit 4 is 1")
    assert port.is_bit_set(4) == True, "Output bit should be settable"
    
    # 3. data.setter should mask inputs
    port.data = 0xFF
    print(f"After port.data = 0xFF: {port} - Expected: Only bits 4-7 are 1")
    assert port.data == 0xF0, f"Expected data 0xF0, got 0x{port.data:02X}"
    
    # 4. getDataToWrite should return 1 for inputs (pullups) and data for outputs
    # Java: return data | direction;
    # data is 0xF0, direction is 0x0F. Result 0xFF.
    write_val = port.get_data_to_write()
    print(f"getDataToWrite: 0x{write_val:02X} - Expected: 0xFF")
    assert write_val == 0xFF
    
    # 5. set_data_from_read should update inputs
    port.set_data_from_read(0xA5) # 1010 0101
    # Direction is 0x0F (Inputs are 0-3). 
    # Data was 0xF0 (initially).
    # Since bit 0 is input and read as 1, it should update.
    # Actually, the logic is: if direction != 0, we update WHOLE data from read.
    print(f"After set_data_from_read(0xA5): {port}")
    assert port.data == 0xA5
    
    print("Verification SUCCESSFUL!")

if __name__ == "__main__":
    test_iowport_logic()
