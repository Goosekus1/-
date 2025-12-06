numbers = []

for i  in range(5):
    num = int(input(f"Введіть число {i+1}: "))
    numbers.append(num)

minimum = min( numbers )

print("Найменше число:", minimum)
