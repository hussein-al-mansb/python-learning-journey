# using JSON

import json
D = {

    "name" : "SW01",
    "ports" : "48",
    "status": "online"
}

res = json.dumps(D)
print(res)
print(type(res))

data = json.loads(res)
print(data)
