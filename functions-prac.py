def fibonacci(n):
    series = []
    a, b = 0, 1
    for i in range(n):
        series.append(a)
        a, b = b, a + b
    return series
print(fibonacci(10))




def even_odd(numbers):
    even_count = 0
    odd_count = 0
    for num in numbers:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return even_count, odd_count
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even, odd = even_odd(nums)

print("Even numbers:", even)
print("Odd numbers:", odd)




def remove_duplicates(lst):
    unique_list = []
    for item in lst:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list
nums = [1, 2, 2, 3, 4, 4, 5]
print(remove_duplicates(nums))