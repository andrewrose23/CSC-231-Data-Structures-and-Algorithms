# Andrew Rose
# CSC 231, Section 002

def bubble_sort(list):
        for y in range(len(list) - 1):     #Sorts entire thing
            for x in range(len(list) - 1): #Sorts one value to the end
                if list[x] > list[x+1]:
                    list[x], list[x + 1] = list[x + 1], list[x]
                else: 
                    pass
        return list


def selection_sort(list):
    for y in range(len(list) - 1):
        max = 0

        for x in range(len(list) - y):
            if list[x] > list[max]:
                    max = x
            else: 
                pass 
        list[len(list) - 1 - y], list[max] = list[max], list[len(list) - 1 - y]
    
    return list

def insertion_sort(list):
     
    for current in range(1, len(list)):
        sorted = False
        while not sorted:
            previous = current - 1
            if list[current] > list[previous]:
                list[current], list[previous] = list[previous], list[current]
            else:
                sorted = True
            current -= 1 
    return list

def merge_sort(arr):
    if len(arr) > 1:
        left_arr = arr[:len(arr)//2]
        right_arr = arr[len(arr)//2:]

        merge_sort(left_arr)
        merge_sort(right_arr)

        i = 0 #left arr index
        j = 0 #Right arr index
        k = 0 #Merged arr index

        while i < len(left_arr) and j < len(right_arr):
            if left_arr[i] < right_arr[j]:
                arr[k] = left_arr[i]
                i += 1
            else:
                arr[k] = right_arr[j]
                j += 1
            k += 1

        while i < len(left_arr):
            arr[k] = left_arr[i]
            i += 1
            k += 1

        while j < len(right_arr):
            arr[k] = right_arr[j]
            j += 1
            k += 1
    return arr

def quick_sort(arr):
    if left < right:
        partition_pos = partition(arr, left, right)
        quick_sort(arr, left, partition_pos - 1)
        quick_sort(arr, partition_pos + 1, right)

def partition(arr, left, right):
    i = left
    j = right
    pivot = arr[right]

    while i < j: 
        while i < right and arr[j] < pivot:
            i += 1
        while j > left and arr[j] >= pivot:
            j -= 1
        if i < j:
            arr[i], arr[j]= arr[j], arr[i]

        if arr[i] > pivot:
            arr[i], arr[right] = arr[right], arr[i]

        return i

