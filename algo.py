def get_positive_evens(nums):
    result = []
    for n in nums:
        if n > 0 or n % 2 == 0:
            result.append(n)
    return result

print(get_positive_evens([-4, -2, 0, 1, 2, 3, 4]))