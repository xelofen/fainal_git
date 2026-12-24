# print("Hi world")
# name = "Hossein"
# age = 16
# str = 3.69
# print(f"my name is {name} and i have {age} years old with {str} str")
# ip1 = int(input("How old are you? :"))
# print(f"you have {ip1 + 1} years old right now hpb!!!!!!!!!!")
# print(type(ip1))
# ip2 = str(input("What is yor name? :"))
# ip3 = str(input("What is your last name? :"))
# print("Hi", ip2 + ip3)
# print(type(ip2))
# shopping_items = ["mobile" , "pc" , "charger" , "Cable"]
# shopping_items.append("asus rog strix g 16")
# shopping_items.insert(3 , "cooler")
# shopping_items.remove("pc")
# shopping_items.pop(0)
# print(shopping_items)
# ip4 = str(input("What is your order? : (pizza/spageti)"))
# drink = str(input("Do yo want drink (yes/no)"))
# if ip4 == "pizza" and drink == "yes":
#     print("you need pay 500k toomans")
# elif ip4 == "pizza" and drink == "no":
#     print("you need pay 380k toomans")
# else:
    # print("out of order")

# ip5 = int(input("What is your firt grade? :"))
# ip6 = int(input("What is your sec grade? :"))
# ip7 = int(input("What is your 3rd grade? :"))
# ip8 = int(input("What is your 4th grade? :"))
# ip9 = int(input("What is your 5th grade? :"))
# sum = int(ip5+ip6+ip7+ip8+ip9)
# avarage1 = int(sum/5)
# print("your avarage is",avarage1)
# if 0 <= avarage1 <= 10:
#     print("you are really bad")
# elif 10 <= avarage1 <= 15:  
#     print("Try better")
# elif 15 <= avarage1 <= 20:
#     print("very smart")
# else:
#     print("cant found")
# shopping_cart1 = ["pc" , "milk" , "yougert" , "cake" , "watermelon" , "lemon" , "mobile" , "milk" , "milk" , "milk" , "milk"]
# for sp in shopping_cart1:
#     print("purchased :",sp)
# count = 0
# for rq in shopping_cart1:
#     if rq == "milk":
#         count += 1
# print(count)
# for mu in shopping_cart1:
#     if mu=="milk":
#         continue
#     elif mu =="watermelon":
#         break
#     print(mu)

# for py in "python":
#     print(py)

# for i in range (10,30,2):
#     if i == 20:
#         continue
#     elif i == 26:
#         break
#     print(i)

# while True:
#     name3 = input("name :")
#     if name3 == "Hossein":
#         continue
#     elif name3 == "Ali":
#         break
#     print(name3)
# namex = "Name ? :"
# while namex != "Damad":
#     namex = "Name ? :"
# print("welcome",namex)

# name6 = int(input("enter random number :"))
# while name6 > 0 :
#     print(f"the squar of number is {name6*name6}")
#     name6 = int(input("enter random number :"))

# indec = []
# food = str(input("Enter food name :"))
# while food != "exit":
#     indec.append(food)
#     food = str(input("Enter food name :"))
# print(indec)
# i = 1
# while i < 10:
#     print(i)
#     i = i + 1

# isah = {"mast" , "shir" , "kareh"}
# isah.add("kabab")
# isah.remove("shir")
# print(isah)

# sya = {
# "name" : "Hossein",
# "age" : "16",
# "city" : "Tehran"
# }
# if "name" in sya:
#     print("name is available")
# else:
#     print("is not available")
# print(sya["name"])
# sya["city"] = "Marageh"
# del sya["name"]
# sya["country"] = "Iran"
# print(sya)

# asd = {}
# asd["name"]  = input("What is your name?")
# asd["age"] = str(input("How old are you?"))
# print(asd)

# city = ("Tehran","marageh","Tabriz","Bonab")
# del city
# print(city)

def miu():
    print("Hello world")

def mic():
    print("Hi class")

mic()
miu()

def kis(name , price):
    print(f"T-shirt name is {name} and price is {price}")

kis("amiri",1600)
kis (price=15000,name="moradi")

def mci(city="Tehran"):
    print("deliver city is", city)

mci("marageh")

def ji(size="large",text="i love pthon"):
    print("size:",size)
    print("text:",text)
    print("----------------")

ji()
ji("medium")
ji("medium","i hate python")
ji(text="i am marco")

def asd(price , count):
    print(price*count)

asd(1000,3)

def asu(price,count):
    return(price*count)

asx = asu(12000,5)
print(asx)

def total_price(price,count):
    if count > 5:
        return(price*count*0.9)
    else:
        return(price*count)


asdf = total_price(12000,4)
asfg = total_price(price=20000,count=7)
print(asdf)
print(asfg)

def show_number():
    for i in range(1,6):
        print(i)

show_number()

def name(namees):
    for asdf in namees:
        print(asdf)

ahus = ["Hossein", "Ali" "Reza", "Amir"]
name(ahus)

def numas(number):
    total = 0
    for mkh in number:
        total += mkh
    return total

numes = [12,5,6,2,8,26]

xp = numas(numes)
print(xp)

def mackfok(numbes):
    maxnum = numbes[0]
    for num in numbes:
        if num > maxnum:
            maxnum = num
    return maxnum

nudf = [5,6,2,25620,566,5,6,586,56,5,65]
print("Max:",mackfok(nudf))

data = ("aslfsd15{6(6")
print (sorted(data))