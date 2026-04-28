# Andrew Rose
# CSC 231, Section 002

class Node:
    def __init__(self, data, next = None, prev = None):
        self.data = data
        self.next = next
        self.prev = prev
    
    def __str__(self):
        return f"Node(data={self.data})"

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    
    def is_empty(self):
        return self.size == 0
    
    def add(self, item):
        new_node = Node(item)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        
        self.size += 1

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current
            current = current.next

    def append(self, item):
        new_node = Node(item)

        if self.is_empty():
            self.add(item)
        else: 
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
            self.size += 1

    def pop(self, index = None):

        if self.is_empty():
            raise IndexError

        current = self.head
        previous = None


        if index is None:
            if self.head.next == None:
                self.head = None
                self.tail = None
                self.size = 0
                return None
            last_node = self.tail.data
            previous = self.tail.prev
            self.tail = previous
            self.tail.next = None
            self.size -= 1 
            return last_node

        else: 
            if not isinstance(index, int):
                raise TypeError
            if index >= self.size:
                raise IndexError
            
            for i in range(index):
                previous = current
                current = current.next

            if previous is None:
                if current.next is None:
                    self.head = None
                    self.tail = None
                    self.size = 0
                    return None
                self.head = current.next
                self.head.prev = None

            elif current.next is None:
                self.tail.prev = self.tail
                self.tail.next = None

            else:
                previous.next = current.next
                current.next.prev = previous
        self.size -= 1 
        return current.data

    def search(self, item):
        if item == None:
            return False
        current = self.head
        if self.head == None:
            return False
        
        while current.data != item:
            if current.next == None:
                return False
            current = current.next
        return True
    
    def remove(self, item):
        current = self.head
        previous = None

        if not self.search(item):
            raise ValueError
        else:
            while current.data is not item:
                if current == None: 
                    return None
                previous = current
                current = current.next
            
            if previous is not None:
                if current.next == None:
                    self.tail = previous
                    previous.next = None
                else:
                    current.next.prev = previous
                    previous.next = current.next

            else:
                self.head = current.next
                if self.head is not None:
                    self.head.prev = None
                else:
                    self.tail = None
            self.size -= 1

