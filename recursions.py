#fibonacci series - time complexity O(2n) space complexity O(n)
# def fib(n):
#     if n == 0 or n == 1:
#         return n
#     else:
#         return fib(n-1) + fib(n-2)
# print(fib(8))

#reverse call stack using linked list
class SinglyNode:
    def __init__(self,val,next=None):
        self.val = val
        self.next = next
    def __str__(self):
        return str(self.val)
Head = SinglyNode(1)
A = SinglyNode(2)
B = SinglyNode(3)
C = SinglyNode(4)

Head.next = A
A.next = B
B.next = C

curr = Head
while curr:
    print(curr,end='->')
    curr = curr.next
print('None')

#time complexity - O(n) space complexity - O(n)
def reverse(node):
    if not node:
        return 
    
    reverse(node.next)
    print(node,end='->')
print(reverse(Head))