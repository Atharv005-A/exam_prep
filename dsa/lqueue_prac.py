class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class queue:
    def __init__(self):
        self.front=None
        self.rear=None

    def enequeue(self,data):
        new_node=Node(data)
        if self.front is None:
            self.front=self.rear=new_node
        else:
            self.rear.next=new_node
            self.rear=new_node
            print("data inserted")

    def dequeue(self):
        if self.front is None:
            print("queue is empty")
        else:
            self.front=self.front.next
            print("data deleted")
            if self.front is None:
                self.rear=None

    def peek(self):
        if self.front is None:
            print("queue is empty")
        else:
            print("top=",self.front.data)

    def display(self):
        if self.front is None:
            print("queue is empty")
        else:
            temp=self.front
            while temp is not None:
                print(temp.data,end="->")
                temp=temp.next
            print("none")

q=queue()
while True:
    print("-----------Queue menu------------")
    print("1.enequeue")
    print("2.dequeue")
    print("3.peek")
    print("4.display")
    print("5.exit")
    ch=int(input("enter your choice"))

    match ch:
        case 1:
            data=int(input("enter value:"))
            q.enequeue(data)
        case 2:
            q.dequeue()
        case 3:
            q.peek()
        case 4:
            q.display()
        case 5:
            print("done")
            break