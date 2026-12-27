class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class stack:
    def __init__(self):
        self.top=None

    def push(self,data):
        new_node=Node(data)
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        if self.top is None:
            print("stack is empty")
        else:
            self.top=self.top.next

    def peek(self):
        if self.top is None:
            print("stack is empty")
        else:
            print("top->",self.top.data)

    def display(self):
        if self.top is None:
            print("stack is empty")
        else:
            temp=self.top
            while temp is not None:
                print(temp.data,end="->")
                temp=temp.next
            print("none")


s=stack()
while True:
    print("------------stack menu-----------")
    print("1.push")
    print("2.pop")
    print("3.peek")
    print("4.display")
    print("5.exit")
    ch=int(input("enter your choice"))

    match ch:
        case 1:
            data=int(input("enter data"))
            s.push(data)
        case 2:
            s.pop()
            print("after pop")
            s.display()
        case 3:
            s.peek()
        case 4:
            s.display()
        case 5:
            print("thank you!")
            break;
        case _:
            print("invalid input")