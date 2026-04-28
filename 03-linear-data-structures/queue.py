# Andrew Rose
# CSC 231, Section 002

class Queue:
    def __init__(self):
        self.waiting_line = []

    def enqueue(self, user):
        self.waiting_line.append(user)

    def dequeue(self):
        if self.waiting_line == []:
            return None
        else:
            return self.waiting_line.pop(0)
    
    def is_empty(self):
        if self.waiting_line == []:
            return True
        else: 
            return False
        
    def __len__(self):
        return len(self.waiting_line)

