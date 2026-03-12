from collections import deque
from copy import deepcopy
class MyStackADT():
    my_deque = None

    def push(self, item):
        if self.my_deque == None:
            self.my_deque = deque()
        self.my_deque.append(item)

    def pop(self):
        if self.my_deque == None:
            return None
        self.my_deque.pop()
        return self.my_deque

    def is_empty(self):
        if self.my_deque == None or len(self.my_deque) == 0:
            return True
        return False

    def peek(self):
        if self.my_deque != None:
            first = deepcopy(self.my_deque[-1])
        return None

    def __str__(self):
        if self.my_deque == None:
            return None
        else:
            x = ""
            for i in reversed(self.my_deque):
                x = x + f"{i}\n"
            return x


def postfix_to_infix(str):
    stack = MyStackADT()
    for i in str.split():
        if i=="":
            continue
        elif i in "+-*/":
            second=stack.pop()
            first=stack.pop()
            element=f"({first} {i} {second})"
            stack.push(element)
        elif i=="=":
            stack.pop()
            return stack
        else:
            stack.push(i)

# ((a + b) * (c - d))
# a b + c d - * =
x="a b + c d - * ="
print(postfix_to_infix(x))

