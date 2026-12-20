import random

letters = "abcdefghijklmnopqrstuvwxyz"
bigletters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
tokens = "/*-+.,;:!*ù$&é(-è_çà)="
numbers = "0123456789"
print("Password Generator : ")
while True:
    list = ""
    password = ""
    istrue = False
    let = input("Letters y/n   :   ")
    nums = input("numbers   y/n  :  ")
    toks = input("tokens   1y/n :   ")
    blit = input("Big Letters  y/n  :  ")
    numbersPassword = int(input("size passwords : "))
    if numbersPassword <= 0:
        print("Size password Less than 0 !")
        continue
    if toks == "y":
        list = list + tokens
        istrue = True
    if nums == "y":
        list = list + numbers
        istrue = True
    if let == "y" :
        istrue = True
        list = list + letters
    if blit == "y":
        list = list + bigletters
    if istrue:
        for i in range(numbersPassword):
            password = password + list[random.randint(0, len(list) - 1)]
        print(password)
        print("-----------------------")
    else:
        print("You need to choose one ")