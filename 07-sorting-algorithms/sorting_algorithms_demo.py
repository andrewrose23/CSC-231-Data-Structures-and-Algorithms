def bubble_sort(list):
    
    for y in range(len(list) - 1):
        for x in range(len(list) - 1):
            if list[x] > list[x + 1]:
                list[x], list[x + 1] = list[x + 1], list[x]
            else: 
                pass
    return list

def selection_sort(list):

    for y in range(len(list)-1):
        max = 0 

        for x in range(len(list) - y):
            if list[x] > list[max]:
                max = x
            else:
                pass
        list[max], list[len(list) - 1 - y] = list[len(list) - 1-y], list[max]

    return list   

def insertion_sort(list):
    for y in range(1, len(list)):
        current = list[y]
        x = y

        while x > 0 and list[x-1] > current:
            list[x] = list[x-1]
            x = x - 1 

        list[x] = current
    return list

def merge_sort(list):

    if len(list) <= 1: 
        return list
    else:
        mid = len(list) // 2
        left = merge_sort(list[0:mid])
        right = merge_sort(list[mid:len(list)])

        i = 0
        j = 0
        k = 0

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                list[k] = left[i]
                i += 1
            else:
                list[k] = right[j]
                j += 1

            k += 1
        while i < len(left):
            list[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            list[k] = right[j]
            j += 1
            k += 1
        
        return list

def quick_sort(list):
    quick_sort_helper(list, 0, len(list)-1)
    return list

def quick_sort_helper(list, first, last):
    if first < last:
        splitpoint = partition(list, first, last)
        quick_sort_helper(list, first, splitpoint - 1)
        quick_sort_helper(list, splitpoint + 1, last)

def partition(list, first, last):
    pivot = list[first]

    left = first + 1
    right = last

    done = False
    while not done:
        while left <= right and list[left] <= pivot:
            left = left + 1

        while right >= left and list[right] >= pivot:
            right = right - 1

        if right < left:
            done = True
        else:
            list[left], list[right] = list[right], list[left]

    list[first], list[right] = list[right], list[first]

    return right



if __name__ == "__main__":
    # You may add code below this line to help you test.
    list = [45, 86, 53, 90, 3, 47, 21, 12, 17, 4, 9, 80, 89, 86]

    print()

    print(f"bubble_sort: {bubble_sort(list)}")

    print(f"selection_sort: {selection_sort(list)}")

    print(f"insertion_sort: {insertion_sort(list)}")

    print(f"merge_sort: {merge_sort(list)}")

    print(f"quick_sort: {quick_sort(list)}")

    print()
