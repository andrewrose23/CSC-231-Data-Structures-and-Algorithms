#Andrew Rose
#CSC 231, Section 002

class Set:
    def __init__(self, capacity):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0
   
    def __str__(self):
        items = [item for bucket in self.buckets for item in bucket]
        return f"Set({items})"
    
    def get_index(self, value):
        if isinstance(value, str):
            value = len(value)
        index = hash(value) % self.capacity
        return index
    
    def add(self, value):
        index = self.get_index(value)
        if value in self.buckets[index]:
            pass
        else:
            self.buckets[index].append(value)
            self.size += 1

    def contains(self, value):
        index = self.get_index(value)
        if value in self.buckets[index]:
            return True
        else:
            return False
    
    def __len__(self):
        return self.size
    
    def remove(self, value):
        if self.contains(value):
            index = self.get_index(value)
            self.buckets[index].remove(value)
            self.size -= 1
        

if __name__ == "__main__":
    # Your driver goes here
    driver_set = Set(3)
    driver_set.add("Andrew")
    driver_set.add(123456)
    driver_set.add("Damir")
    driver_set.add(23456)

    print(f"contains the word something: {driver_set.contains("something")}")
    print(f"contains the word Andrew: {driver_set.contains("Andrew")}")
    print(driver_set)
    driver_set.remove("Andrew")
    print(driver_set)

    print(f"Len of set: {len(driver_set)}")

    s = Set(10)
    print(s)
    s.add('apple')
    s.add('orange')
    s.add('fig')
    s.add('fig')
    s.add('grape')
    s.add('banana')
    print(s)
    print(len(s))

