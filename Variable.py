# int(Integer)
num1 = 100
num2 = 200
print("The sum of", num1, "and", num2, "is", num1 + num2)

num3 = -1000
print("Negative : " , num3)

#float
price = 99.99
pi =3.14
print(price)
print(pi)

print(type(price))
print(type(num1))

# Boolean 

is_loggedIn = True
is_loggedOut = False
print(is_loggedIn)
print(is_loggedOut)
print(10 > 5 )
print(True == 1)
print (False ==0)

# complex Number

c = 4 + 4j 
print(c.real)
print(c.imag)

name ="AshokIt"
print(name[0])
print(len(name))
print(name.upper())
print(name.lower())
x = name.lower()
print(x)
print(name) #Immutable 

list =[10,20,30,40,50]
list.append(60)
list.remove(30)
list[0] = 1000
print(list)

list1 =[1,2,3,4,5,6]
for num in list1 :
    print(num)

    print(type(list1))

tuple =(1,2,3) # we can't modify tuple 
print(tuple)
print(tuple[0])
#tuple[0] = 1000
print(tuple)    

set ={1,2,2,3,3,4}
print(set)

languages ={
    "Frontend" :"ReactJs",
    "Backend" : "SpringBoot",
    "DataBase" : "MangoDB",
    "AI" : "Gen AI"
}
languages["upcoming"] ="Agent"

print(languages)

calculator ={
    "+" : lambda num1,num2 :num1+num2
}
print(calculator["+"](100,200))
