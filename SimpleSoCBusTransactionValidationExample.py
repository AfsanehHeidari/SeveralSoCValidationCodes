#transactions = [(address, data, operation), ...]
transactions = [
    (0x1000, 0x55, "WRITE"),
    (0x1000, 0x55, "READ"),
    (0x2000, 0xAA, "WRITE"),
    (0x2000, 0xBB, "READ"),  # Wrong value
    (0x3000, 0xCC, "WRITE"),
    (0x3000, 0xCC, "READ")
]


memory = {}

# Process each transaction
def process_transaction(addr, data, op):
    if op == "WRITE":
        memory[addr] = data
        print(f"[WRITE] Addr={hex(addr)} Data={hex(data)}")

    elif op == "READ":
         expected = memory.get(addr, None)
         if expected == data:
             print(f"[PASS] Read Addr={hex(addr)} got {hex(data)}")
        
         else:
            print(f"[FAIL] Read Addr={hex(addr)} expected {hex(expected)} got {hex(data)}")

# Run validation
print("Starting bus transaction validation...\n")
for addr, data, op in transactions:
    process_transaction(addr, data, op)

print("\nValidation complete.")    
