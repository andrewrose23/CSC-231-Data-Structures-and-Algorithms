# Andrew Rose 
# CSC 231, Section 002


def sequential_search(some_list, some_target):
    target_found = False
    i = 0 
    while not target_found and i < len(some_list):
        if some_list[i] == some_target:
            target_found = True
            return target_found, i
        else: 
            i += 1
    return target_found, None

def smart_sequential_search(some_list, some_target):
    for item in some_list:
        if not isinstance(item, (int, float)):
            raise ValueError
    i = 0
    while i < len(some_list):
        if some_list[i] == some_target:
            return True, i
        if some_list[i] > some_target:
            return False, None
        i += 1
    return False, None



def binary_search(some_list, some_target):
    for item in some_list:
        if not isinstance(item, (int, float)):
            raise ValueError
    target_found = False

    low = 0
    high = len(some_list) - 1

    while low <= high:
        mid = (low + high) // 2

        if some_list[mid] > some_target:
            high = mid - 1

        elif some_list[mid] < some_target:
            low = mid + 1 
        
        elif some_list[mid] == some_target:
            return True, mid
        
    return False, None
        



        


if __name__ == "__main__":
    # You may add code below this line to help you test.


    andrews_list = [1,2,3,4,5,6,7,8,9]
    print(sequential_search(andrews_list, 4))
    print(smart_sequential_search(andrews_list, 9))
    print(binary_search(andrews_list, 8))
    print(binary_search(andrews_list, 40))


    
    value_error_list = [3, 5, "f", "t", 7]
    try:
        print(smart_sequential_search(value_error_list, 5))
    except ValueError:
        print("Raised ValueError")

