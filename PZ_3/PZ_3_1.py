#Даны два целых числа: A, B. Проверить истинность высказывания: 
#«Хотя бы одно из чисел A и B четное»
a, b = input("введите число а: "), input("введите число б: ")

while type(a) != int:
    try:
        a = int(a)
    except ValueError:
        print("число не число")
        a = input("введите число а: ")

while type(b) != int:
    try:
        b = int(b)
    except ValueError:
        print("число не число")
        b = input("введите число б: ")

if a / 2 == a // 2 or b / 2 == b // 2:
    print("true")
else:
    print("false")
