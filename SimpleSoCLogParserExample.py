# log file lines
log_lines = [
    "[TEST] Memory test: PASS",
    "[TEST] Cache test: FAIL",
    "[TEST] DMA test: PASS",
    "[TEST] Interrupt test: PASS",
    "[TEST] Clock test: FAIL"
]

# Simple log parser
def parse_logs(logs):
    summary={"PASS": 0, "FAIL": 0}
    for line in logs:
        if "PASS" in line:
            summary["PASS"] += 1
            print(f"[OK] {line}")
        elif "FAIL" in line:
            summary["FAIL"] +=1
            print(f"[ERROR] {line}")

    return summary

result = parse_logs(log_lines)

print("\n---Test summary---")
print(f"Passed:{result['PASS']}")
print(f"FAILED:{result['FAIL']}")