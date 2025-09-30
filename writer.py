import yaml

data={
    "name": "Sreeja",
    "age": 21,
    "lang": ["python","c", 'java'],
    "address":{
        "city": "hyd",
        "zip": 58493
    }

}

with open("writer.yaml","w")as f:
    yaml.dump(data,f,default_flow_style=False,sort_keys=False)

#new file xyz is not created explicitly