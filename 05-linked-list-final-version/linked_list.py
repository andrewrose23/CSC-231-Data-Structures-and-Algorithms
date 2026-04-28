# Andrew Rose
# CSC 231, Section 002

class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next

    def __str__(self):
        return f"Node(data={self.data})"

class LinkedList:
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
            self.tail = new_node
            self.size += 1

    def pop(self, index = None):
        current = self.head
        previous = None

        if self.is_empty():
            raise IndexError

        if index is None:
            while current.next is not None:
                previous = current
                current = current.next
            data = current.data

            previous.next = None
            self.tail = previous

        else:
            if not isinstance(index, int):
                raise TypeError
            if index < 0 or index >= self.size:
                raise IndexError

            for i in range(index):
                previous = current
                current = current.next
            data = current.data
            if previous is not None:
                previous.next = current.next
            else: 
                self.head = current.next

        self.size -= 1
        return data

    def search(self, item):
        current = self.head

        while current.data != item:
            if current.next == None or self.is_empty():
                return False
            current = current.next
        return True
    
    def remove(self, item):
        current = self.head
        previous = None

        if not self.search(item):
            raise ValueError

        while current.data is not item:
            previous = current
            current = current.next
        if previous == None:
            if current.next == None:
                self.tail = None
            self.head = current.next
        else:
            if current == self.tail:
                self.tail = previous
            previous.next = current.next
        self.size -= 1

