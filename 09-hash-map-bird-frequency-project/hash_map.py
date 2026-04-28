# Andrew Rose
# CSC 231, Section 002

class Node:
    def __init__(self, key, value, next = None):
        self.key = key 
        self.value = value
        self.next = next

class HashMap:
    def __init__(self, size = 10):
        self.size = size
        self.table = [None] * size
        self.keys = []

    def hash(self, key):
        return hash(key) % self.size


    def __setitem__(self, key, item):
        index = self.hash(key)
        check_current = self.table[index]

        if check_current == None:
            self.table[index] = Node(key, item)
            self.keys.append(key)
            return
        while check_current.next is not None:
            if check_current.key == key:
                check_current.value = item
                return
            check_current = check_current.next

        if check_current.key == key:
            check_current.value = item

        else:
            check_current.next = Node(key, item)
            self.keys.append(key)

    def __getitem__(self, key):
        index = self.hash(key)
        current = self.table[index]

        while current is not None:
            if current.key == key:
                return current.value
            current = current.next
        raise KeyError(key)

    def __delitem__(self, key):
        
        previous = None
        index = self.hash(key)
        current = self.table[index]

        while current is not None:
            if current.key == key and previous == None:
                self.table[index] = current.next
                try: self.keys.remove(key)
                except ValueError:
                    pass
                return
            if current.key == key and previous != None:
                previous.next = current.next
                try: self.keys.remove(key)
                except ValueError:
                    pass
                return
            previous = current
            current = current.next
        raise KeyError(key)

    def __contains__(self, key):
        index = self.hash(key)
        current = self.table[index]
        while current is not None:
            if current.key == key:
                return True
            current = current.next
        return False

    def get_keys(self):
        return self.keys

