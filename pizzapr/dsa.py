stack=[]
while True:
    print("/n 1.push 2.pop 3.peek 4.display 5.exit")
    c=int(input("enter you choice:"))
    if c==1:
        v=int(input("enter a value"))
        stack.append()
        print("pushed",v)
    elif c==2:
        if not stack:
            print("stack empty")
        else:
            print("popped",stack.pop())
    elif c==3:
        if not stack:
            print("stack is empty")
        else:
            print("top")
    elif c==4:
        print("stack",stack)
    else:
        print("invalid choice")


#circular queue
n=3
queue=[None]+3
front=0
rear=0

queue[rear]=10
rear=(rear+1)%size

[10 -------]
[10,20,----]
[10,20,30,]
delete ->10

[-10]

circular movements
