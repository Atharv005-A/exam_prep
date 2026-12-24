class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Queue:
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
            print(data," inserted")

    def dequeue(self):
        if self.front is None:
            print("queue is empty ")
        else:
            self.front=self.front.next
            print("dequeued")
            if self.front is None:
                self.rear =None

    def peek(self):
        if self.front is None:
            print("queue is empty")
        else:
            print("front->",self.front.data)

    def display(self):
        if self.front is None:
            print("queue is empty")
        else:
            temp=self.front
            while temp is not None:
                print(temp.data,end="->")
                temp=temp.next

q=Queue()
while True:
    print("\n------------------Queue Menu-----------------")
    print("1.Enequeue")
    print("2.Dequeue")
    print("3.Peek")
    print("4.Display")
    print("5.Exit")
    ch=int(input("enter your choice:"))
    match ch :
        case 1:
            data=int(input("enter element:"))
            q.enequeue(data)
        case 2:
            q.dequeue()
            print("after dequeue:")
            q.display()
        case 3:
            q.peek()
        case 4:
            q.display()
        case 5:
            print("thank you!! this is end of program")
            break
        case _:
            print("invid input")
