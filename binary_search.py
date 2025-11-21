#linear search TC - O(n)
def linear_search(arr,key):
    for i in range(len(arr)):
        if arr[i] == key:
            return True
    return False
# print(linear_search(arr,key))

def binary_search(arr,key):
    L ,R = 0, len(arr)-1
    while L <= R:
        mid = L+(R-L)//2
        if arr[mid] == key:
            return True
        elif arr[mid] < key:
            L = mid+1
        else:
            R = mid-1
    return False
# arr = [1,2,3,-4,-3,7,6,9,0]
# arr = sorted(arr)
# key = 8
# print(binary_search(arr,key))

def binary_search_condition(arr):
  N = len(arr)
  L = 0
  R = N - 1
  while L < R:
    M = (L + R) // 2
    if arr[M]:
      R = M
    else:
      L = M + 1
  return L
arr = [False, False, True, True, True]
print(binary_search_condition(arr))