# Andrew Rose
# CSC 231, Section 002

class Node:
    def __init__(self, key, value, next = None):
        self.key = key
        self.value = value
        self.next = next
    def __str__(self):
        return f"{self.value}"

class HashMap:
    def __init__(self, size = 10):
        self.size = size
        self.table = [None] * self.size
        self.keys = []

    def __setitem__(self, key, item):
            
        new_node = Node(key, item)
        hash_key = self.__hash__(key)
        current = self.table[hash_key]
        if key in self.keys:
            self.table


        if current is None:
            self.table[hash_key] = new_node
        else:
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.keys.append(key)
        
             
    def __hash__(self, key):
        if isinstance(key, int):
            pass

        if isinstance(key, str):
            key = int(len(list(key)))
        
        hash_key = key % self.size

        return hash_key
    
    def __getitem__(self, key):
        hash_key = self.__hash__(key)
        current = self.table[hash_key]
        if current is None:
            raise KeyError
        elif current.key == key:
            return current.value

        else:
            while current.key != key:
                if current.next is None:
                    raise IndexError
                current = current.next
        return current.value
    
    def __delitem__(self, key):
        hash_key = self.__hash__(key)
        current = self.table[hash_key]
        previous = None

        if key not in self.keys:
            raise KeyError
        while current.key != key:
            previous = current
            current = current.next 

        self.table[hash_key] = None
        if previous is not None:
            previous.next = None

        self.keys.remove(key)
    
    def __contains__(self, key):
        if key in self.keys:
            return True
        return False

    def get_keys(self):
        return self.keys

