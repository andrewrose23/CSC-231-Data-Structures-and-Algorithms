#Andrew Rose, CSC 231-002, 1/30/2026
def compute_stats(file):
    numbers = []
    #Open the file, set varibles, and append the file to numbers list as integer.
    with open(file, "r") as number_file:
        count, total= 0, 0
        for line in number_file:
            numbers.append(int(line.strip()))

        #Sort numbers list, set largest and smallest value to each end.
        numbers.sort()
        largest_value = numbers[-1]
        smallest_value = numbers[0]

        #Calculate the total using for loop.
        for value in numbers:
            total += value
        count = len(numbers)

    #If list is not even, then median is middle index, else floor of divison and previous are middle indexs.
    if len(numbers)% 2 != 0:
        middle_index = len(numbers) // 2
        median = numbers[middle_index]
    else:
        floor = len(numbers) // 2
        ceiling = floor - 1
        median = (numbers[floor] + numbers[ceiling])/2
        
    #Print values.
    print(f"Count: {count}\nAverage: {total/count}\nMin: {smallest_value}\nMax: {largest_value}\nMedian: {median}")

