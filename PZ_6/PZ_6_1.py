#Даны целые числа N (>2), A и B. 
#Сформировать и вывести целочисленный список размера 10, первый элемент которого равен A, второй равен B, а каждый последующий элемент равен сумме всех предыдущих.
a = input("Введите число a: ")
b = input("Введите число b: ")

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
        b = input("введите число b: ")

lst = [a, b]
for i in range(2, 10):
    lst.append(sum(lst))

print("Список:", lst)
