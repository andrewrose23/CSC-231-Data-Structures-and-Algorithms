from doubly_linked_list import DoublyLinkedList
class QueuePythonList:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)
    
    def is_empty(self): 
        return len(self.items) == 0
    
    def __len__(self):
        return len(self.items)
    
class QueueLinkedList:
    def __init__(self):
        self.items = DoublyLinkedList()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)

    def is_empty(self):
        return self.items.is_empty()

    def __len__(self):
        return self.items.size

