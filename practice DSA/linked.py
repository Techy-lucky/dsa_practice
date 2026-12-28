class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class linkedlist:
    def __init__(self):
        self.head = None

    def append(self,data):
        if self.head is None:
            self.head = Node(data)
            return
        else:
            temp = self.head
            while temp:
                temp = self.head
                temp = temp.next
                temp.next = data
                

    def display(self):
        if self.head is None:
            print("print head is empty")
        else:
            temp = self.head
            while temp:
                print(temp.data)
                temp = temp.next


l = linkedlist()
l.append(1)
l.append(2)
l.append(3)
l.append(4)

l.display()
