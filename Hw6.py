class queue:
    def __init__(self):
        self.list=[]
    def enqueue(self,x):
        self.list.append(x)
    def dequeue(self):
        return self.list.pop(0)

        
    def display(self):
        print(self.list)
num=queue()
x=str(input('Enter player to add: '))
y=str(input('Enter player to add: '))
z=str(input('Enter player to add: '))
w=str(input('Enter player to add: '))
v=str(input('Enter player to add: '))
number=int(input('Enter: '))

num.enqueue(x)
num.enqueue(y)
num.enqueue(z)
num.enqueue(w)
num.enqueue(v)
num.display()
for i in range(number):
    num.enqueue(num.dequeue())
num.display()
