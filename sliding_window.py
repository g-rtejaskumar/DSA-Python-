#variable length
#Time Complexity : O(N)

def longest_sub_sequence(s):
    n = len(s)
    l, longest = 0, 0
    sett = set()
    for r in range(n):
        while s[r] in sett:
            sett.remove(s[l])
            l += 1
        w = (r-l) + 1
        longest = max(longest, w)
        sett.add(s[r]) 
    return longest
string = "abcabcbb"
print(longest_sub_sequence(string))

#fixed length
#Time Complexity : O(n)
#Space Complexity : O(1)
def max_subarray_avg(arr, k):
    n = len(arr)
    curr_sum = 0
    for i in range(k):
        curr_sum += arr[i]
    max_avg = curr_sum/k
    for i in range(k,n):
        curr_sum += arr[i]
        curr_sum -= arr[i-k]
        avg = curr_sum/k
        max_avg = max(max_avg, avg)
    return max_avg
a = [1,12,-5,-6,50,3]
k = 4
print(max_subarray_avg(a,k))