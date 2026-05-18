dic = {'id1' : {'name': 'Rahul',
             'email': 'rahul@gmail.com'},
    'id2' : {'name':'Ram',
             'email':'ramu@gmail.com'}
}

name = input("enter a name:  ")
if name == dic['id1']['name']:
   print(dic['id1']['email'])
elif name == dic['id2']['name']:
   print(dic['id2']['email'])
else:
   print("Contact not found")
