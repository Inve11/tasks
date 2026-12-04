numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

# TODO заменить значение пропущенного элемента средним арифметическим

summary_1 = sum(numbers[:4])
summary_2 = sum(numbers[5:])
quantity = len(numbers)

middle = (summary_1 + summary_2) / quantity
numbers[4] = middle

print("Измененный список:", numbers)
