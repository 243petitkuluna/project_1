import json

name = input("tell me your name: ")
age = input("what's your age?: ")

data = {"name": name, "age": age}
with open("data.json", "w") as f:
    json.dump(data, f)
    
print("MF is saved")