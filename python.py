import yaml

with open("python.yaml", "r") as f:
    data= yaml.safe_load(f)

print(data)