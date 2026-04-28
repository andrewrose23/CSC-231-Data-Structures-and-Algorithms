# Andrew Rose
# CSC 231, Section 002

from stack import Stack

with open("undo/undo3.txt", "r") as file1:
    
    my_stack = Stack()

    for line in file1:
        line = line.rstrip("\n")

        for character in line:
            if character == "<":
                my_stack.pop()
            else: 
                my_stack.push(character)

    print(my_stack) 
