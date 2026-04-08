class node:
    def __init__(self, data):
        self.data = data
        self.next = None 
        
n1 = node(9)
n2 = node(4)
n3 = node(2)
n4 = node(3)
n5 = node(5)


n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5

head = n1 
tail = n5
temp = head 
while temp:
    print(temp.data)
    temp = temp.next
count = 0
temp = head
while temp:
    count += 1
    temp = temp.next
print("length:", count)
print("head:", head.data)
print("tail", tail.data)