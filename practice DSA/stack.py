class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class stack:
    def __init__(self):
        self.top = None

    def push(self,data):
        new = Node(data)
        new.next = self.top
        self.top = new

    def pop(self):
        if self.top is None:
            print("stack is empty:")
        else:
            self.top = self.top.next

    def peek(self):
        if self.top is None:
            print("stack is empty:")
        else:
            return self.top.data

    def dis(self):
        if self.top is None:
            print("stack is empty:")
        else:
            temp = self.top
            while temp:
                print(temp.data)
                temp = temp.next
s = stack()
s.push(1)
s.push(2)
s.push(3)
print(s.peek())
s.dis()
s.pop()
print(s.peek())
        

