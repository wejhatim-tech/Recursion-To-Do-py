
#1. Recursive Binary Search
def rBinarySearch(arr, value):
    if len(arr) == 0:
        return False 
    mid = len(arr) // 2
    if arr[mid] == value:
        return True 
    elif value < arr[mid]:
        return rBinarySearch(arr[:mid], value) #ما قبل ال mid
    else:
        return rBinarySearch(arr[mid + 1:], value) # من بعد mid لنهاية القائمة

#2. Greatest Common Factor — GCF
def gcf(a, b):
    if a == b:
        return a
    elif a > b:
        return gcf(a - b, b)
    else:
        return gcf(a, b - a)

#3. Bonus — Tarai
def tarai(x, y, z):
    if x <= y:
        return y
    return tarai(
        tarai(x - 1, y, z),
        tarai(y - 1, z, x),
        tarai(z - 1, x, y)
    )

print(tarai(10, 2, 9))
