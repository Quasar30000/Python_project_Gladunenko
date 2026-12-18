#Составить функцию, которая выведет на экран строку,
#одержащую задаваемое с клавиатуры число символов.
def print_line(n):
    print('*' * n)

n = input("Введите количество символов: ")

while type(n) != int:
    try:
        n = int(n)
    except ValueError:
        print("число не число")
        n = input("Введите количество символов: ")

print_line(n)
