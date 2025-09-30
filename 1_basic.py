import yaml

data = {
  "name": "sree",
  "age": 21,
  "employee": True
}

with open("nested.yaml", "w") as f:
  yaml.dump(data,f)

print('YAML file created')