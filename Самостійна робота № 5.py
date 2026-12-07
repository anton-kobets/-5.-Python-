numbers = [12, 45, 2, 89, 34, 6, 90, 23]

minimum = numbers[0]
maximum = numbers[0]
for value in numbers:
    if value < minimum:
        minimum = value
    if value > maximum:
        maximum = value

difference = maximum - minimum

print(f"Мінімум: {minimum}, Максимум: {maximum}, Різниця: {difference}")
