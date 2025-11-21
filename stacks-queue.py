#stacks
stack=[]
#push into the stack - O(1)
stack.append(1)
stack.append(2)
stack.append(3)
print(stack)

#pop from stack - O(1)
x = stack.pop()
print(x)
print(stack)

#peek - O(1)
print(stack[-1])

#check stack is empty or not - O(1)
if stack:
    print(True)
    stack.pop()
else:
    print(False)
print(stack)

#queue
from collections import deque
q = deque()

#enqueue - O(1)
q.append(1)
q.append(2)
q.append(3)
print(q)

#dequeue
q.popleft()
print(q)

#peek - O(1)
print(q[0],q[-1])

#check queue is empty or not - O(1)
if q:
    print(True)
    q.popleft()
else:
    print(False)
print(q)