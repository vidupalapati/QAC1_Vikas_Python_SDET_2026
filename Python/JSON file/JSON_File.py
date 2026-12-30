#Case -3
#Update the existing JSON
import json

#Step -1 - read the JSON file
with open ('employee.json','r') as json_file:
    data = json.load(json_file)

print(data)
#Step - 2 - Update the values

