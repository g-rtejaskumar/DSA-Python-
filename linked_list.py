class SingleNode:
    def __init__(self ,val ,next=None):
        self.val = val
        self.next = next

    def __str__(self):
        return str(self.val)

Head = SingleNode(1)
A = SingleNode(3)
B = SingleNode(4)
C = SingleNode(7)
D = SingleNode(4)
E = SingleNode(8)

Head.next = A
A.next = B
B.next = C

# print(Head)

# curr = Head
# while curr:
#     print(curr,end=" -> ")
#     curr = curr.next

# def display(head):
#     curr = head
#     elements = []
#     while curr:
#         elements.append(str(curr.val))
#         curr = curr.next
#     print(" -> ".join(elements))
# display(Head)

# def search(head, val):
#     curr = head
#     while curr:
#         if val == curr.val:
#             return f"Value {val} found in the linked list."
#         curr = curr.next
#     return f"Value {val} not found in the linked list."
# val = int(input("Enter value to search: "))
# print(search(Head, val))

# def insert_beginning(head,val):
#     new_node = SingleNode(val)
#     new_node.next = head
#     return new_node
# Head = insert_beginning(Head, 2)
# display(Head)

# def insert_end(head,val):
#     new_node = SingleNode(val)
#     if head is None:
#         return new_node
#     curr = head
#     while curr.next:
#         curr = curr.next
#     curr.next = new_node
#     return head
# Head = insert_end(Head, 10)
# display(Head)

# def insert_between(head, target, val):
#     curr = head
#     while curr:
#         if target == curr.val:
#             new_node = SingleNode(val)
#             new_node.next = curr.next
#             curr.next = new_node
#             break
#         curr = curr.next
#     return head
# Head = insert_between(Head, 3, 5)
# display(Head)

# def delete_beginning(head):
#     if head is None:
#         return None
#     return head.next
# Head = delete_beginning(Head)
# display(Head) 

# def delete_end(head):
#     if head is None:
#         return None
#     if head.next is None:
#         return None
#     curr = head
#     while curr.next.next:
#         curr = curr.next
#     curr.next = None
#     return head
# Head = delete_end(Head)
# display(Head)

# def delete_between(head, target):
#     if head is None:
#         return None
#     if head.val == target:
#         return head.next
#     curr = head
#     while curr.next and curr.next.val != target:
#         curr = curr.next
#     if curr.next:
#         curr.next = curr.next.next
#     return head
# Head = delete_between(Head,4)
# display(Head)



class DoubleNode:
    def __init__ (self, val, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev
    
    def __str__(self):
        return str(self.val)

head = DoubleNode(1)
A = DoubleNode(2, prev=head)
B = DoubleNode(3, prev=A)
C = DoubleNode(5, prev=B)
D = DoubleNode(8, prev=C)
tail = DoubleNode(10,prev=D)

head.next = A      # Connect head to A
A.next = B         # Connect A to B
B.next = C         # Connect B to C
C.next = D         # Connect C to D
D.next = tail

def display_double(head):
    curr = head
    elements = []
    while curr:
        elements.append(str(curr.val))
        curr = curr.next
    print(" <-> ".join(elements))
# display_double(head)

# def insert_at_beginning(head, tail, val):
#     new_node = DoubleNode(val, next=head)
#     head.prev = new_node
#     return new_node, tail
# head, tail = insert_at_beginning(head, tail, 0)
# display_double(head)

# def insert_at_end(head, tail, val):
#     new_node = DoubleNode(val, prev=tail)
#     tail.next = new_node
#     return head, new_node
# head, tail = insert_at_end(head, tail, 20)
# display_double(head)

# def insert_in_between(head,tail,target,val):
#     curr = head
#     while curr:
#         if curr.val == target:
#             new_node = DoubleNode(val)
#             new_node.prev = curr
#             new_node.next = curr.next
#             if curr.next:
#                 curr.next.prev = new_node
#             else:
#                 tail = new_node
#             curr.next = new_node
#             break
#         curr = curr.next
#     return head,tail
# head, tail = insert_in_between(head,tail,2,8)
# display_double(head)

# def delete_in_beginning(head,tail):
#     if head is None:
#         return None,None
#     if head.next is None:
#         return None,None
#     new_node = head.next
#     new_node.prev = None
#     return new_node,tail
# head, tail = delete_in_beginning(head,tail)
# display_double(head)

# def delete_in_end(head,tail):
#     if tail is None:
#         return None,None
#     if tail.prev is None:
#         return None,None
#     new_tail = tail.prev
#     new_tail.next = None
#     return head,new_tail
# head, tail = delete_in_end(head, tail)
# display_double(head)

