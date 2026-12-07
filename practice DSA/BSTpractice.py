class Node :
    def __init__(self,value):
        self.left = None
        self.data = value
        self.right = None

class BST :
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

    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

    def preorder(self,rt):
        if rt is None:
            return
        else:
            print(rt.data,end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)


    def postorder(self,rt):
        if rt is None:
            return
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data,end=" ")

    def search(self,key):
        temp = self.root
        while temp:
            if temp.data == key:
                return True
            elif key < temp.data :
                temp =temp.left
            else:
                temp =temp.right

    def minmax(self,rt):
        if rt is None:
            return
        temp = rt 
        while temp.left:
            temp = temp.left
        print("\nmin :",temp.data)
        temp =rt
        while temp.right:
            temp = temp.right
        print("max :",temp.data)

    def averageofscore(self,rt):
        if rt is None:
            return 0
        return(rt.data +self.averageofscore(rt.left)+self.averageofscore(rt.right))
    def studentcount(self,rt):
        if rt is None:
            return 0
        return(1 + self.studentcount(rt.left)+ self.studentcount(rt.right))

    def scorecount(self,rt):
        if rt is None:
            return 0
        count = 0
        if rt.data > 50:
            count = 1
        return(count + self.scorecount(rt.left) + self.scorecount(rt.right))

    def deletenode(self,rt,val):
        if rt is None:
            return None

        if val<rt.data:
            rt.left = self.deletenode(rt.left,val)
        elif val > rt.data:
            rt.right = self.deletenode(rt.right,val)

        else:
            if rt.left is None:
                return rt.right
            if rt.right is None:
                return rt.left

            succ = self.successor(rt)
            rt.data = succ.data
            rt.right = self.deletenode(rt.right,succ.data)

        return rt

    def successor(self,temp):
        temp =temp.right
        while temp is not None and temp.left is not None:
            temp = temp.left
        return temp

b1 = BST()
b1.insert(Node(34))
b1.insert(Node(12))
b1.insert(Node(4))
b1.insert(Node(25))
b1.insert(Node(67))
b1.insert(Node(48))
b1.insert(Node(58))
b1.insert(Node(87))

print("inorder")
b1.inorder(b1.root)

print("\npreorder")
b1.preorder(b1.root)

print("\npostorder")
b1.postorder(b1.root)
print()

b1.minmax(b1.root)

print("\nstudent score abovwe 50 is ",b1.scorecount(b1.root))

b1.root = b1.deletenode(b1.root, 4)
print("\nInorder after delete : ")
b1.inorder(b1.root)

# b1.search(int(input("enter the search value : ")))
if b1.search(67):
    print("Node found")
else:
    print("not found")

StudentScore = b1.averageofscore(b1.root)
StudentCount = b1.studentcount(b1.root)
Average = StudentScore/StudentCount
print("Average Score : ",Average)