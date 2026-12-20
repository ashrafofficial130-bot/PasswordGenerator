import random

letters = "abcdefghijklmnopqrstuvwxyz"
tokens = "/*-+.,;:!*ù$&é(-è_çà)="
numbers = "0123456789"
print("Password Generator : ")
while True:
    list = ""
    password = ""
    istrue = False
    let = int(input("Letters  1-yes/2-no  :   "))
    nums = int(input("numbers   1-yes/2-no  :  "))
    toks = int(input("tokens   1-yes/2-no   :    "))
    numbersPassword = int(input("size passwords : "))
    if numbersPassword <= 0:
        print("Size password Less than 0 !")
        continue
    if toks == 1:
        list = list + tokens
        istrue = True
    if nums == 1:
        list = list + numbers
        istrue = True
    if let == 1 :
        istrue = True
        list = list + letters
    if istrue:
        for i in range(numbersPassword):
            password = password + list[random.randint(0, len(list) - 1)]
        print(password)
        print("-----------------------")
    else:
        print("You need to choose one ")