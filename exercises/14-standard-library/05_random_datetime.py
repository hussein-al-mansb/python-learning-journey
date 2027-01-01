import random
from datetime import datetime

statuses = ["Online", "Offline", "Maintenance"]
sel = random.choice(statuses)
print(sel)

if sel == "Offline":
    print("Alert: Server is down")
    now=datetime.now()
    print(now)
else:
    print("No alert")
