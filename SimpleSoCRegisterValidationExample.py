
# Simple SoC Register Validation Example
# This script simulates reading and writing to SoC registers
soc_registers  = {
    0x00: 0xAB,
    0X04: 0X00,
    0X08: 0XFF,
    0X0C: 0X55
}

# Functions to read registers
def read_register(addr):
    return soc_registers.get(addr,None)

# Function to write registers
def write_register(addr, value):
    if addr in soc_registers:
        soc_registers[addr] = value
        return True
    return False

# Simple validation function
def validate_register(addr, expected_value):
    actual = read_register(addr)
    if actual == expected_value:
        print(f"[PASS] Register {hex(addr)} = {hex(actual)}")
    else:
        print(f"[FAIL] Register {hex(addr)} expected {hex(expected_value)}, got {hex(actual)}")

print("Starting SoC validation test...")

# Initial validations
write_register(0x04, 0x77)
write_register(0x0C, 0x99)

#validate registers
validate_register(0x00, 0xAB)
validate_register(0x04, 0x77)
validate_register(0x08, 0xFF)
validate_register(0x0C, 0x99)

print("Validation complete.")
