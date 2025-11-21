class TreeNode:
    def __init__(self,val,left=None,right=None):
        self.val = val
        self.left = left
        self.right = right
    
    def __str__(self):
        return str(self.val)
    
A = TreeNode(1)
B = TreeNode(2)
C = TreeNode(3)
D = TreeNode(4)
E = TreeNode(5)
F = TreeNode(6)

A.left = B
A.right = C
B.left = D
B.right = E
C.left = F

print(A)

#recursive pre order traversal (DFS) Time: O(n) Space: O(n)
def pre_order(node):
    if not node:
        return
    print(node)
    pre_order(node.left)
    pre_order(node.right)

pre_order(A)
print()
#recursive in order traversal (DFS) Time: O(n) Space: O(n)
def in_order(node):
    if not node:
        return
    in_order(node.left)
    print(node)
    in_order(node.right)

in_order(A)
print()
#recursive post order traversal (DFS) Time: O(n) Space: O(n)
def post_order(node):
    if not node:
        return
    post_order(node.left)
    post_order(node.right)
    print(node)

post_order(A)
print()

#iterative pre order traversal (DFS) Time: O(n) Space: O(n)
def pre_order_iterative(node):
    stk = [node]
    while stk:
        node = stk.pop()
        print(node)
        if node.right:
            stk.append(node.right)
        if node.left:
            stk.append(node.left)

pre_order_iterative(A)
print()

#level order traversal (BFS) Time: O(n) Space: O(n)
from collections import deque
def level_order(node):
    q = deque()
    q.append(node)
    while q:
        node = q.popleft()
        print(node)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)

level_order(A)
print()

#check if value exists (dfs) Time: O(n) Space: O(n)
def search(node, target):
    if not node:
        return False
    if node.val == target:
        return True
    return search(node.left, target) or search(node.right,target)

print(search(A,52))
print()

#Binary search trees(BST)
A2 = TreeNode(3)
B2 = TreeNode(1)
C2 = TreeNode(4)
D2 = TreeNode(0)
E2 = TreeNode(5)
F2 = TreeNode(2)

A2.left = B2
A2.right = C2
B2.left = D2
B2.right = E2
C2.left = F2

print(A2)

def search_bst(node, target):
    if not node:
        return False
    if node.val == target:
        return True
    if node.val < target:
        return search_bst(node.right, target)
    else:
        return search_bst(node.left, target)

print(search_bst(A2, 3))