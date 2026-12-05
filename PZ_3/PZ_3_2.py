#Смоделировать простейший калькулятор, умеющий выполнять 4 основные 
#арифметические операции 
a = input("введите первое число: ")
op = input("введите операцию(+, -, *, /): ")
b = input("введите второе число: ")

while type(a) != int:
    try:
        a = int(a)
    except ValueError:
        print("число не число")
        a = input("введите первое число")

while op != "+" and op != "-" and op != "*" and op != "/":
    print("неправильная операция")
    op = input("введите операцию(+, -, *, /): ")

while type(b) != int:
    try:
        b = int(b)
    except ValueError:
        print("число не число")
        b = input("введите второе число")

if op == "/" and b == 0:
    print("на ноль делить нельзя")
    exit()


if op == "+":
    a += b
    print(f"ответ: {a}")

if op == "-":
    a -= b
    print(f"ответ: {a}")

if op == "*":
    a *= b
    print(f"ответ: {a}")

if op == "/":
    a /= b
    print(f"ответ: {a}")
