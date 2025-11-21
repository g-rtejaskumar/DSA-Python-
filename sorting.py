#bubble sort
A = [-5,3,2,1,-3,-3,7,2,2]
def bubble_sort(arr):
    flag = True
    while flag:
        flag = False
        for i in range(1,len(arr)):
            if arr[i-1] > arr[i]:
                arr[i-1],arr[i] = arr[i],arr[i-1]
                flag = True
    return arr

print(bubble_sort(A))

#insertion sort
B = [-5,3,2,1,-3,-3,7,2,2]
def insertion_sort(arr):
    n = len(arr)
    for i in range(1,n):
        for j in range(i, 0, -1):
            if arr[j-1] > arr[j]:
                arr[j-1],arr[j] = arr[j],arr[j-1]
            else:
                break
    return arr
# print(insertion_sort(B))

#selection sort
C = [-5,3,2,1,-3,-3,7,2,2]
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1,n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i],arr[min_idx] = arr[min_idx],arr[i]
    return arr
# print(selection_sort(C))

#merge sort
D =[-5,3,2,1,-3,-3,7,2,2]
def merge_sort(arr):
    if len(arr) == 1:
        return arr
    m = len(arr)//2
    L = merge_sort(arr[:m])
    R = merge_sort(arr[m:])
    L = merge_sort(L)
    R = merge_sort(R)
    l, r = 0, 0
    i = 0
    l_len, r_len = len(L), len(R)
    sorted_arr = [0] * len(arr)
    while l < l_len and r < r_len:
        if L[l] < R[r]:
            sorted_arr[i] = L[l]
            l += 1
        else:
            sorted_arr[i] = R[r]
            r += 1
        i += 1
    while l < l_len:
        sorted_arr[i] = L[l]
        l += 1
        i += 1
    while r < r_len:
        sorted_arr[i] = R[r]
        r += 1
        i += 1
    return sorted_arr

# print(merge_sort(D))

#quick sort
E =[-5,3,2,1,-3,-3,7,2,2]
def quick_sort(arr):
    n = len(arr)
    if n <= 1:
        return arr
    p = arr[-1]
    left = [x for x in arr[:-1] if x <= p]
    right = [x for x in arr[:-1] if x > p]
    left = quick_sort(left)
    right = quick_sort(right)
    return left + [p] + right
# print(quick_sort(E))

#counting_sort
F = [-5,3,2,1,-3,-3,7,2,2]
def counting_sort(arr):
    n = len(arr)
    maxx = max(arr)
    count = [0] * (maxx+1)
    for x in arr:
        count[x] += 1
    i = 0
    for c in range(maxx+1):
        while count[c] > 0:
            arr[i] = c
            i += 1 
            count[c] -= 1
    return arr
# print(counting_sort(F))

#sorting of tuples
I = [(1,2),(4,1),(2,3),(2,1),(5,3),(1,2)]
sorted_I = sorted(I, key = lambda x: x[0])
print(sorted_I)