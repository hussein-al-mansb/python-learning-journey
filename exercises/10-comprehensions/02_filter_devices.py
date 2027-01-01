devices = ["R1", "SW1", "R2", "SW2", "FW1"]

res = [x for x in devices if x.startswith("R")]
print(res)
