# Andrew Rose
# CSC 231 section 002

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
        if self.size == 0:
            return True
        else:
            return False

    def add(self, item):
        new_node = Node(item, self.head, None)

        if not self.is_empty():
            self.head.prev = new_node
        else:
            self.tail = new_node

        self.head = new_node
        self.size += 1


    def __iter__(self):
        current = self.head
        while current is not None:
            yield current
            current = current.next
    
    def append(self, item):
        new_node = Node(item, None, self.tail)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1


    def pop(self, pos = None):
        if self.is_empty():
            raise IndexError
        if pos is None:
            pos = self.size - 1
        if type(pos) != int:
            raise TypeError
        if pos < 0 or pos >= self.size:
            raise IndexError
        
        if pos == 0:
            tail_data = self.head.data
            self.head = self.head.next
            self.size -= 1
            if self.size == 0:
                self.tail = None
            else:
                self.head.prev = None
            return tail_data
        
        current_node = self.head
        i = 0 
        while i < pos - 1:
            current_node = current_node.next
            i += 1

        tail_data = current_node.next.data
        current_node.next = current_node.next.next

        if current_node.next == None:
            self.tail = current_node
        self.size -= 1
        return tail_data


    def search(self, item):
        current_node = self.head
        while current_node is not None:
            if current_node.data == item:
                return True
            else:
                current_node = current_node.next
        return False
    
    def remove(self, item):
        current_node = self.head
        while current_node is not None and current_node.data != item:
            current_node = current_node.next
        if current_node is None:
            raise ValueError
        if current_node == self.head:
            self.head = current_node.next
            if self.head is not None:
                self.head.prev = None
            else: 
                self.tail = None
        elif current_node == self.tail:
            self.tail = current_node.prev
            self.tail.next = None

        else:
            current_node.prev.next = current_node.next
            current_node.next.prev = current_node.prev
        self.size -= 1

