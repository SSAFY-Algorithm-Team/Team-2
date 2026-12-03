N = int(input())
arr1 = list(map(int, input().split()))
M = int(input())
arr2 = list(map(int, input().split()))

arr1.sort()
for elem in arr2:
    left = 0
    right = N-1
    while left <= right:
        target = elem
        mid = (left+right)//2
    
        if target == arr1[mid]:
            print(1)
            break
        elif target >arr1[mid]:
            left = mid+1
        else:
            right = mid-1
    else:
        print(0)
        
        