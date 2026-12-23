def find_average(numbers):
    total = 0
    count = 0

    for i in range(len(numbers) + 1):
        num = numbers[i]
        if num > 0:
            total =+ num
            count += 1

    if count = 0:
        return 0
    
    average = total / count
    return avg

my_list = [10, -5, 20, 0, 30]
result = find_average(my_list)
print("Среднее значение: " + result)