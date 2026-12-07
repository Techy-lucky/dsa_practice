class Node:
    def __init__(self,value):
        self.left = None
        self.data = value
        self.right = None

class Bst:
    def __init__(self):
        self.root = None

    def insert(self,new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root
            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return 
                    temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return
                    temp = temp.right

    def ascorder(self,rt):
        if rt is None:
            return
        else:
            self.ascorder(rt.left)
            print(rt.data,end=" ")
            self.ascorder(rt.right)

    def minmax(self,rt):
        if rt is None:
            return
        temp = rt
        while temp.left:
            temp = temp.left
        print("\nmin :",temp.data)
        temp = rt
        while temp.right:
            temp = temp.right
        print("max :",temp.data)

    def countscroe(self,rt):
        if rt is None:
            return 0
        count = 0
        if rt.data > 50:
            count = 1
        return(count + self.countscroe(rt.left)+ self.countscroe(rt.right))
    


b = Bst()
b.insert(Node(45))
b.insert(Node(34))
b.insert(Node(64))
b.insert(Node(24))
b.insert(Node(74))

print("\nascorder")
b.ascorder(b.root)

b.minmax(b.root)

print("score count average abovfe 50 :",b.countscroe(b.root))