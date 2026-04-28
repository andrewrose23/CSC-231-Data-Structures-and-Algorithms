# Andrew Rose
# CSC 231, Section 002

class Stack:
    def __init__(self):
        self.items = []
        

    def __str__(self):
        return "".join(self.items)
        #return f"{self.items}"

    def push(self, new_item):
        self.items.append(new_item)

    
    def pop(self):
        if self.items == []:
            return None
        else:
            return self.items.pop() 
    
    def peek(self):
        if self.items == []:
            return None
        else:
            return self.items[-1]
            

    def is_empty(self):
        if self.items == []:
            return True
        else: 
            return False
        
    def __len__(self):
        return(len(self.items))

