person = {
   "name": "Marek",
   "surname": "Banach",
   "age": 25,
   "hobby": ["swimming","excursions",'bicycle' , 'cycki'],
   "married": True,
   "phone":{"landline":"123444321","mobile":"777888999", "workphone": '313131444' }
}

print(person["hobby"])
print(person["name"])
print(person)
person["surname"] = 'nowak'
person["married"] = False
person["sex"]  = 'Man'
print(person)


for data,me in person.items():
  # print(f"The count of {fruit} is {count}")