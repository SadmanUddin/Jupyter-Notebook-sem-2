import json

people_string = '''
{
"people" : [
    {
        "name":"sadman uddin",
        "phone":465452853,
        "emails":["sadman123@gmail.com","sadmanuddin@gmail.com"],
        "has_licence": false
    },
    {   "name":"farhan uddin",
        "phone":4655552352853,
        "emails": null,
        "has_licence": true
    }   
    ]
}'''

data = json.loads(people_string)

print(data)
print(type(data))
print(type(data['people']))

for i in data['people']:
    print(i['name'])
    print(i)

for i in data['people']:
    del i['phone']

new_string = json.dumps(data, indent=2, sort_keys = True)

print(data)