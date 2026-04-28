# Andrew Rose
# CSC 231, section 002

class DynamicArray:
    def __init__(self, capacity):
        self.capacity = capacity
        self.array = [None] * capacity
        self.size = 0

    def get_size(self):
        return self.size
    
    def get_capacity(self):
        return self.capacity

    def __str__(self):
        return str(self.array[:self.size])
    
    def append(self, value):
        if self.size < self.capacity:
            self.array[self.size] = value
            self.size += 1
            

        else:
            self.capacity = self.resize(self.capacity)
            self.array[self.size] = value
            self.size += 1
        
    def resize(self, capacity):
        for number in range(capacity):
            self.array = self.array + [None]
        new_size = capacity * 2
        return new_size
    
    def get(self, index):
        return self.array[index]
    
    def set(self, i, value):
        self.array[i] = value


    def pop(self):
        popped_value = self.array[self.size - 1]
        self.array[self.size - 1] = None
        self.size -= 1
        return popped_value



if __name__ == "__main__":
    # Your driver goes here
    arr = DynamicArray(3)
    print(arr)
    arr.append(1)
    print(arr)

    arr.append(2)
    print(arr)

    arr.append(3)
    print(arr)

    arr.append(4)
    print(arr)

    arr.set(3, 3000)
    print(arr)
    print(arr.get(2))
    print(arr.pop())

    print(arr)

