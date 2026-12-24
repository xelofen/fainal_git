print("Welcome to Quiz game !")
print("menu:")
menu = {
"1" : "Math Quiz",
"2" : "Geographu Quiz",
"3" : "Exit"
}
math_quiz = {
"2 * 2 ?" : "4",
"7 + 8 ?" : "15",
"20 - 7 :" : "13"
}
geo_quiz = {
"capital of Iran?":"Tehran",
"capital of France?":"Paris",
"capital of Japan?":"Tokyo"
}
for key in menu:
    print(key,"-",menu[key])

choice = input("Select an option :")
score = 0 
if choice == "1":
    print("\nMath quiz")
    for question in math_quiz:
        answer = input (question + "")
        if answer== math_quiz[question]:
            print("correct")
            score += 1 
        else:
            print("Wrong")
elif choice == "2":
    print("\nGeography Quiz")
    print("\nMath quiz")
    for question in geo_quiz:
        answer = input (question + "")
        if answer== geo_quiz[question]:
             print("correct")
             score += 1 
        else:
             print("Wrong")
elif choice == "3":
    print("exiting the game...")          
else:
    print("Invaild option!!") 