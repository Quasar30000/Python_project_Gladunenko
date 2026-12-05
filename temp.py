#Даны два целых числа A и B (A < B)
#Найти сумму всех целых чисел от A до B включительно.
a = input("введите меньшее число: ")
b = input("введите больше число: ")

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

k = a + 1
sam = a

while k < b + 1:
    sam += k
    k += 1

print(sam)
