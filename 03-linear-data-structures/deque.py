# Andrew Rose
# CSC 231, Section 002

class Deque:

    def __init__(self):
        self.items = []
    
    def __str__(self):
        return f"{self.items}"

    def add_front(self, new_item):
        self.items.insert(0, new_item)

    def add_rear(self, new_item):
        self.items.append(new_item)

    def remove_front(self):
        if self.items == []:
            return None
        else:
            return self.items.pop(0)
        

    def remove_rear(self):
        if self.items == []:
            return None
        else:
            return self.items.pop()

    def is_empty(self):
        if self.items == []:
            return True
        else:
            return False


    def __len__(self):
        return len(self.items)

