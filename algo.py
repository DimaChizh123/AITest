def get_positive_evens(nums):
    result = []
    for n in nums:
        if n > 0 and n % 2 == 0:
            result.append(n)
    return result

def get_negative_evens(nums):
    return nums - get_positive_evens(nums)

print(get_positive_evens([-4, -2, 0, 1, 2, 3, 4]))
print(get_negative_evens([-4, -2, 0, 1, 2, 3, 4]))