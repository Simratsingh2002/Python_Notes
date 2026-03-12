from collections import deque
mydeque=deque()
mydeque.append("xyz")
mydeque.append("abc")
mydeque.rotate()
mydeque.appendleft("hhh")
mydeque.popleft()
print(mydeque)
"""In Queue(fifo) ,enqueue means adding in the end  deque means removing the first ,peak means showing first element"""
"""stack (filo) adding element is push on top ,pop is removing top , peak means showing the most top  """
"""MyQUEUEADT froom queue methods are
enqueue(item): Adds an item to the rear of the queue.
dequeue(): Removes and returns the item at the front of the queue.
is_empty(): Checks if the queue is empty and returns a boolean value.
size(): Returns the number of items currently in the queue.
front(): Returns the item at the front of the queue without removing it.
rear(): Returns the item at the rear of the queue without removing it.
clear(): Removes all items from the queue, making it empty.
peek(): Returns the item at the front of the queue without removing it (similar to front()).
to_list(): Returns a list containing all the items in the queue while preserving their order."""
"""My STACK ADT methods from stack are
push(item): Adds an item to the top of the stack.
pop(): Removes and returns the item from the top of the stack.
is_empty(): Checks if the stack is empty and returns a boolean value.
size(): Returns the number of items currently in the stack.
top(): Returns the item at the top of the stack without removing it.
clear(): Removes all items from the stack, making it empty.
peek(): Returns the item at the top of the stack without removing it (similar to top()).
to_list()"""