class node:
    def __init__(self, data):
        self.data = data
        self.next = None 
        
n1 = node(10)
n2 = node(20)
n3 = node(30)
n4 = node(40)
n5 = node(50)
n6 = node(70)


n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5
n5.next = n6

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