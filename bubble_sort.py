def bubble_sort(arr):
    sorteou = False
    while (not sorteou):
        arr2 = arr.copy()
        for i, el in enumerate(arr):
            if (i > 0):
                if arr[i-1] > arr[i]:
                    temp = arr[i]
                    arr[i] = arr[i-1]
                    arr[i-1] = temp
        if arr == arr2:
            sorteou = True
    
    return arr


arr = [5,7,8,2,3,9,6]

print(bubble_sort(arr))
