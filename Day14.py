# class Solution(object):
#     def maxArea(self, height):
#         """
#         :type height: List[int]
#         :rtype: int
#         """
#         volume = []
#         len_list = len(height)
#         for i in range(len_list):
#             for j in range(i + 1, len_list):
#                 volume.append(min([height[j] , height[i]]) * (j - i))
#
#         return max(volume)
#
# sol=Solution()
# # height=[1,8,6,2,5,4,8,3,7]
# height = [1,1]
# print(sol.maxArea(height))

# import math
# print(math.factorial(52)/(math.factorial(5)*math.factorial(52-5)))
#
# print(math.comb(52,5))

# def test1():
#     l=[]
#     for i in range(1000):
#         l=l+[i]
#
# def test2():
#     l=[]
#     for i in range(1000):
#         l.append(i)
#
# def test3():
#     l = [i for i in range(1000)]
#
# def test4():
#     l = list(range(1000))
#
# import timeit
# t1=timeit.Timer(test1)
# print(t1.timeit(number=1000))
# t2=timeit.Timer(test2)
# print(t2.timeit(number=1000))
# t3=timeit.Timer(test3)
# print(t3.timeit(number=1000))
# t4=timeit.Timer(test4)
# print(t4.timeit(number=1000))
# x = list(range(20000))
# def test5():
#     x.pop()
#
# def test6():
#     x.pop(0)
#
# import timeit
# t1=timeit.Timer("test5()","from __main__ import test5")
# print(t1.timeit(10000))
# t2=timeit.Timer("test6()","from __main__ import test6")
# print(t2.timeit(10000))

# import timeit
# import random
#
# for i in range(10000,1000001,20000):
#     t=timeit.Timer("random.randrange(%d) in x" % i,"from __main__ import random, x")
#     x=list(range(i))
#     lst_time=t.timeit(number=1000)
#     x={j:None for j in range(i)}
#     d_time=t.timeit(number=1000)
#     print(d_time)

class Stack(object):
    def __init__(self):
        self.stack = []
    def push(self, x):
        self.stack.append(x)
    def pop(self):
        return self.stack.pop()
    def peek(self):
        return self.stack[-1]
    def isEmpty(self):
        return self.stack == []
    def size(self):
        return self.stack.__len__()

# s=Stack()
# print(s.isEmpty())
# s.push(1)
# print(s.isEmpty())
# s.pop()
# print(s.isEmpty())

#括号匹配检测
def parchecker(symbolString):
    s=Stack()
    balanced = True
    item=0
    while item<len(symbolString) and balanced:
        if symbolString[item]=="(":
            s.push(symbolString[item])
        else:
            if s.isEmpty():
                balanced = False
            else:
                s.pop()
        item+=1
    if s.isEmpty() and balanced:
        return True
    else:
        return False

#十进制转二进制
def tentotwo(integer):
    s=Stack()
    while integer//2!=0 or integer%2:
        s.push(integer%2)
        integer//=2
    binstring=""
    while not s.isEmpty():
        binstring+=str(s.pop())
    return binstring
# print(tentotwo(10))
# print(tentotwo(100))

#十进制转其他
def tentoAll(integer,index):
    s=Stack()
    while integer//index!=0 or integer%index!=0:
        s.push(integer%index)
        integer//=index
    binstring=""
    while not s.isEmpty():
        binstring+=str(s.pop())
    return binstring
# print(tentotwo(10))
# print(tentotwo(100))

# print(tentoAll(10, 8))
# print(tentoAll(100, 8))


def middletoBackward(string):
    middle_process=Stack()
    outcome=[]
    symbol_dict={"(":1,"+":2,"-":2,"*":3,"/":3,")":3}
    while string:
        if string[0] in symbol_dict:
            if string[0]=="(":
                middle_process.push(string[0])
            elif string[0]==")":
                Flag=True
                while Flag:
                    para=middle_process.pop()
                    if para=="(":
                        Flag=False
                    else:
                        outcome.append(para)
            else:
                if middle_process.isEmpty():
                    middle_process.push(string[0])
                else:
                    while not symbol_dict[middle_process.peek()]<symbol_dict[string[0]]:
                        outcome.append(middle_process.pop())
                        if middle_process.isEmpty():
                            break
                    middle_process.push(string[0])
        else:
            outcome.append(string[0])
        string=string[1:]
    while not middle_process.isEmpty():
        outcome.append(middle_process.pop())
    return "".join(outcome)

# print(middletoBackward("a-b*c-d"))

def doMath(string):
    outcome=Stack()
    for token in string:
        if token not in ["+","-","*","/"]:
            outcome.push(int(token))
        else:
            back=outcome.pop()
            former=outcome.pop()
            if token=="+":
                outcome.push(back+former)
            elif token=="-":
                outcome.push(former-back)
            elif token=="*":
                outcome.push(back*former)
            else:
                outcome.push(former/back)
    return "".join(str(outcome.peek()))

# print(doMath("111*-1-"))

#队列
class Queue(object):
    def __init__(self):
        self.queue=[]
    def enqueue(self,x):
        self.queue.append(x)
    def dequeue(self):
        return self.queue.pop(0)
    def isEmpty(self):
        return len(self.queue)==0
    def size(self):
        return len(self.queue)

#传土豆（队列）
def transferPotato(list_name,num):
    existing_people=Queue()
    for i in list_name:
        existing_people.enqueue(i)
    while not existing_people.size() == 1:
        for j in range(num):
            existing_people.enqueue(existing_people.dequeue())
        existing_people.dequeue()
    return existing_people.dequeue()

# name=["1","2","3","4","5","6"]
# print(transferPotato(name,7))

#双端队列
class Deque(object):
    def __init__(self):
        self.deque=[]
    def addFront(self,x):
        self.deque.insert(0,x)
    def addRear(self,x):
        self.deque.append(x)
    def removeFront(self):
        return self.deque.pop(0)
    def removeRear(self):
        return self.deque.pop()
    def isEmpty(self):
        return len(self.deque)==0
    def size(self):
        return len(self.deque)

#回文检测
def palChecker(string):
    deque=Deque()
    Flag=True
    for i in string:
        deque.addRear(i)
    while Flag and deque.size()>1:
        if deque.removeRear()!=deque.removeFront():
            Flag=False
    return Flag

# string="abcdcbe"
# print(palChecker(string))

#链表构建
#node类
class Node(object):
    def __init__(self,value):
        self.value=value
        self.next=None

    def getData(self):
        return self.value

    def getNext(self):
        return self.next

    def setData(self,newvalue):
        self.value=newvalue

    def setNext(self,newnext):
        self.next=newnext

# temp=Node(93)
# print(temp.getData())
# print(temp.getNext())

class UnorderedList(object):
    def __init__(self):
        self.head=None
    def isEmpty(self):
        return self.head==None
    def add(self,item):
        temp=Node(item)
        temp.setNext(self.head)
        self.head=temp
    def length(self):
        count=0
        collection=self.head
        while collection != None:
            count+=1
            collection=collection.getNext()
        return count
    def search(self,item):
        found=False
        current=self.head
        while current!=None and found==False:
            print(current)
            if item==current.getData():
                found=True
            else:
                current=current.getNext()
        return found
    def remove(self,item):
        found=False
        current=self.head
        previous=None
        while current!=None and found==False:
            if item==current.getData():
                found=True
                if previous==None:
                    self.head=current.getNext()
                else:
                    previous.next=current.getNext()
            else:
                previous = current
                current=current.getNext()
        if found:
            print("deleted")
        else:
            print("not found")

# if __name__=="__main__":
#     mylist=UnorderedList()
#     mylist.add(1)
#     mylist.add(2)
#     mylist.add(3)
#     print(mylist.length())
#     mylist.remove(2)
#     print(mylist.length())

#有序列表
class OrderedList(object):
    def __init__(self):
        self.head=None
    def isEmpty(self):
        return self.head==None
    def length(self):
        count=0
        collection=self.head
        while collection != None:
            count+=1
            collection=collection.getNext()
        return count
    def search(self,item):
        found=False
        current=self.head
        stop = False
        while current!=None and found==False and stop==False:
            print(current)
            if item==current.getData():
                found=True
            else:
                if item<current.getData():
                    stop=True
                else:
                    current=current.getNext()
        return found
    def remove(self,item):
        found=False
        current=self.head
        previous=None
        stop = False
        while current!=None and found==False and stop==False:
            if item==current.getData():
                found=True
                if previous==None:
                    self.head=current.getNext()
                else:
                    previous.next=current.getNext()
            else:
                if item<current.getData():
                    stop=True
                else:
                    previous = current
                    current=current.getNext()
        if found:
            print("deleted")
        else:
            print("not found")

    def add(self,item):
        current=self.head
        previous=None
        while current!=None:
            if item<current.getData():
                break
            else:
                previous=current
                current=current.getNext()
        if previous==None:
            temp = Node(item)
            self.head=temp
            temp.next = current
        else:
            temp=Node(item)
            previous.next=temp
            temp.next=current

#递归学习
def listsum(numlist):
    if len(numlist)==1:
        return numlist[0]
    else:
        return numlist[0]+listsum(numlist[1:])

#将整数转换为2-16进制字符串
def toStr(n,base):
    stringbase="0123456789ABCDEF"
    if n<base:
        return stringbase[n]
    else:
        return toStr(n//base,base)+stringbase[n%base]

#将整数转换为2-16进制字符串(Stack)
result = []
def toStrStack(n,base):
    rstack = Stack()
    stringbase = "0123456789ABCDEF"
    if n<base:
        rstack.push(stringbase[n])
    else:
        rstack.push(stringbase[n%base])
        toStrStack(n // base, base)
    while not rstack.isEmpty():
        result.append(rstack.pop())
        print(result)
    return "".join(result)

# if __name__ == "__main__":
#     print(toStrStack(4,2))

# print(toStr(5,2))

#用小乌龟模块绘制螺旋线
# if __name__=="__main__":
#     from turtle import *
#     myTurtle=Turtle()
#     myWin=myTurtle.getscreen()
#
#     def drawspiral(myTurtle,linelen):
#         if linelen>0:
#             myTurtle.forward(linelen)
#             myTurtle.right(90)
#             drawspiral(myTurtle,linelen-5)
#     drawspiral(myTurtle,100)
#     print("done")
#     myWin.exitonclick()

#递归绘制分形树
if __name__=="__main__":
    from turtle import *
    myTurtle=Turtle()
    myWin=myTurtle.getscreen()

    def drawtree(myTurtle,linelen):
        if linelen>5:
            myTurtle.forward(linelen)
            myTurtle.right(20)
            drawtree(myTurtle,linelen-15)
            myTurtle.left(40)
            drawtree(myTurtle,linelen-10)
            myTurtle.right(20)
            myTurtle.backward(linelen)
    drawtree(myTurtle,100)
    print("done")