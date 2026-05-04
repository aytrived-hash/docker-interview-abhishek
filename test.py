import threading
import random
class LinkedList:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None
        self.index = None
        
class Queue:
    def __init__(self):
        self.head = LinkedList(0)
        self.tail = LinkedList(0)
        
        self.head.next = self.tail
        self.tail.prev = self.head
        
        self.lock = threading.Lock()
        self.array = []
    
    def insert(self, node):
        temp = self.tail.prev
        self.tail.prev = node
        node.next = self.tail
        node.prev = temp
        temp.next = node
    
    def pop(self):
        if self.head.next == self.tail:
            return None
        
        node = self.head.next
        
        #remove it from LL
        self.head.next = node.next
        node.next.prev = self.head
        
        index = node.index
        last_node = self.array[-1]
        
        self.array[index] = last_node
        last_node.index = index
        
        self.array.pop()
        
        return node.val
        
    def enqueue(self, value):
        with self.lock:
            node = LinkedList(value)
            node.index = len(self.array)
            self.array.append(node)
            self.insert(node)
    
    def deque(self):
        with self.lock:
            return self.pop()
    
    def getRandom(self):
        with self.lock:
            if not self.array:
                return None
            
            index = random.randint(0, len(self.array) - 1)
            return self.array[index].val
            

if __name__ == "__main__":
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(3)
    queue.enqueue(1)
    queue.enqueue(5)
    
    print(queue.deque())
    print(queue.deque())
    
    print(queue.getRandom())
    
        