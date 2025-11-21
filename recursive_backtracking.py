#subset problem
#Time complexity:O(2^n)
def subset(nums):
    n = len(nums)
    res, sol = [], []
    def backtrack(i):
        if i == n:
            res.append(sol[:])
            return
        #Dont pick nums[i]
        backtrack(i+1)
        #pick nums[i]
        sol.append(nums[i])
        backtrack(i+1)
        sol.pop()
    backtrack(0)
    return res
nums = [1,2,3]
print(subset(nums))