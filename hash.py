# #hashsets
s = set()
print(s)
s.add(1)
s.add(2)
s.add(3)
s.add(0)
print(s)

# #lookup if item in set - o(1)
if 1 in s:
    print(True)

# #remove 
s.remove(2)
print(s)

#set construction - o(s) s is the length
s = "aaaaabbbbbccccccccddddeeeeeee"
sett = set(s)
print(sett)

#hashmaps - dictionaries
d = {'greg':1, 'steve':2, 'jim':3}
print(d)

#add a key:val in dict - O(1)
d['arg']=4
print(d)

#check the presence of key in dict- - O(1)
if 'steve' in d:
    print(True)

#check the value corresponding to the key - O(1)
print(d['arg'])

#loop over key:value pairs - O(n)
for key, val in d.items():
    print(f'key:{key}, val:{val}')

from collections import defaultdict, Counter
default = defaultdict(int)
default[2]
print(default)

string='aaaaaaabbbcccdddddeeefff'
c = Counter(string)
print(c)