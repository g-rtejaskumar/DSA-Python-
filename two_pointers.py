def sorted_square(nums):
    n = len(nums)
    l, r = 0, n - 1
    res = []
    while l <= r:
        if abs(nums[l]) > abs(nums[r]):
            res.append(nums[l] ** 2)
            l += 1
        else:
            res.append(nums[r] ** 2)
            r -= 1
    return res[::-1]
a = [-4,-1,0,3,10]
print(sorted_square(a))
