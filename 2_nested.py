import yaml

data = {
  "name": "sree",
  "age": 21,
  "employee": True,
  "number": [12,21,45],
  "address": {
      "street": "Wall Street",
      "city": "Cape",
      "state": "CA",
      "zip": 200334
  }
}

with open(r"C:\Users\SreejaPakkiru\YAML\1_nested.yaml", "w") as f:
  yaml.dump(data,f, sort_keys=False) #to preserve order

print('YAML file created')

with open(r"C:\Users\SreejaPakkiru\YAML\1_nested.yaml", "r") as f:
  dataRead = yaml.load(f, Loader=yaml.FullLoader)

print(dataRead["name"])# sree
print(dataRead["address"]["city"]) # Cape

#Or validate YAML without Python:

# pip install yamllint
# yamllint example.yaml