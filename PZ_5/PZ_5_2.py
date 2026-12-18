#Описать функцию InvertDigits(K), меняющую порядок следования цифр целого положительного числа K на обратный
#(K — параметр целого типа, являющийся одновременно входным и выходным).
#С помощью этой функции поменять порядок следования цифр на обратный для каждого из пяти данных целых чисел.
def InvertDigits(K):
    result = 0
    while K > 0:
        result = result * 10 + K % 10
        K //= 10
    return result


k = input("Введите число: ")

while type(k) != int:
    try:
        k = int(k)
    except ValueError:
        print("число не число")
        k = input("Введите число: ")

print(f"InvertDigits({k}) = {InvertDigits(k)}")
