num=[10,20,30,40,50]
print(f"original list is : {num}")
num.insert(2,80)
print(f"the list after inserting element 80 is :{num}")
num.reverse()
print(f"the list after reversing is : {num}")

fruit=('apple','banana','watermelon','grapes')
print(f"the tuple of fruits is: {fruit}")
print("length of the tuple is :",len(fruit))
print('count of apple is:',fruit.count(fruit))

set1={1,23,4,34,'apple','mango','black'}
set1.add('banglore')
print("set after adding banglore",set1)
a={2,3,4,5,6,7,8,}
b={9,10,11}
print("a union b is:",a|b)

dic={'MT26CS100':'SRUJAN','MT26AI200':'DHANUSH','MT26AE300':'KRISHNA'}
print(dic)
dic['MT26AI250']='RISHABH'
print('dictionar after addition:',dic)

def process_list(items):
    items.append("New Item")
    print("Updated List:", items)

def process_tuple(coordinates):
    print("First item:", coordinates[0])
    print("Total items:", len(coordinates))
    
def process_dict(student):
    for key, value in student.items():
        print(f"{key}: {value}")

my_list = ["Apple", "Banana"]
my_tuple = (10, 20, 30)
my_dict = {"name": "Atharva", "age": 20}

process_list(my_list)
process_tuple(my_tuple)
process_dict(my_dict)





