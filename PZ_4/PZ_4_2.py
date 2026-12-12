n = input("введите число: ")

while n != int():
  try:
    n = int(n)
  except Value error:
  print("число не число")
  n = input("введите число: ")

while n != 0:
  m = n % 10
  print(m)
  n //= 10
